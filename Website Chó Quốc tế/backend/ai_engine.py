"""Modular AI model providers for the DogHub consultation backend."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

from knowledge import build_system_prompt, rule_based_reply


class BaseAIProvider(ABC):
    """Base interface for all pluggable AI chat providers."""

    provider_name: str = "base"
    model_name: str = "unknown"

    @abstractmethod
    def generate(
        self,
        message: str,
        history: list[dict[str, str]],
        profile: dict[str, Any] | None,
    ) -> str:
        """Return an assistant response for the given message, history, and user profile."""


class FallbackProvider(BaseAIProvider):
    """Zero-dependency local rule-based advisor backed by DogHub knowledge."""

    provider_name = "fallback"
    model_name = "doghub-rules-v1"

    def generate(
        self,
        message: str,
        history: list[dict[str, str]],
        profile: dict[str, Any] | None,
    ) -> str:
        return rule_based_reply(message, profile)


class TransformersProvider(BaseAIProvider):
    """Runs a local Hugging Face folder (e.g. ./models/my-model) or model ID via transformers."""

    provider_name = "transformers"

    def __init__(self, model_path_or_id: str, max_new_tokens: int = 384, temperature: float = 0.6) -> None:
        from transformers import AutoModelForCausalLM, AutoTokenizer  # type: ignore
        import torch  # type: ignore

        self.model_name = model_path_or_id
        self.max_new_tokens = max_new_tokens
        self.temperature = temperature
        self._torch = torch

        self.tokenizer = AutoTokenizer.from_pretrained(model_path_or_id, trust_remote_code=True)
        device_map = "auto" if torch.cuda.is_available() else None
        dtype = torch.float16 if torch.cuda.is_available() else torch.float32
        self.model = AutoModelForCausalLM.from_pretrained(
            model_path_or_id,
            torch_dtype=dtype,
            device_map=device_map,
            trust_remote_code=True,
        )
        self.model.eval()

    def generate(
        self,
        message: str,
        history: list[dict[str, str]],
        profile: dict[str, Any] | None,
    ) -> str:
        system_prompt = build_system_prompt(profile, message)
        messages = [{"role": "system", "content": system_prompt}]
        for turn in history[-8:]:
            role = "assistant" if turn.get("role") == "assistant" else "user"
            messages.append({"role": role, "content": turn.get("content", "")})
        messages.append({"role": "user", "content": message})

        if hasattr(self.tokenizer, "apply_chat_template"):
            prompt_text = self.tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
            )
        else:
            prompt_text = "\n".join(f"{m['role'].upper()}: {m['content']}" for m in messages) + "\nASSISTANT:"

        inputs = self.tokenizer(prompt_text, return_tensors="pt")
        device = next(self.model.parameters()).device
        inputs = {k: v.to(device) for k, v in inputs.items()}

        with self._torch.no_grad():
            output_ids = self.model.generate(
                **inputs,
                max_new_tokens=self.max_new_tokens,
                do_sample=self.temperature > 0,
                temperature=max(self.temperature, 1e-5),
                pad_token_id=self.tokenizer.eos_token_id,
            )

        new_tokens = output_ids[0][inputs["input_ids"].shape[1] :]
        return self.tokenizer.decode(new_tokens, skip_special_tokens=True).strip()


class LlamaCppProvider(BaseAIProvider):
    """Runs a local GGUF model placed in backend/models/ using llama-cpp-python."""

    provider_name = "llamacpp"

    def __init__(self, gguf_path: str, n_ctx: int = 4096, n_gpu_layers: int = 0) -> None:
        from llama_cpp import Llama  # type: ignore

        resolved = Path(gguf_path)
        if not resolved.exists():
            raise FileNotFoundError(f"Không tìm thấy tệp mô hình GGUF: {resolved}")

        self.model_name = resolved.name
        self.llm = Llama(model_path=str(resolved), n_ctx=n_ctx, n_gpu_layers=n_gpu_layers, verbose=False)

    def generate(
        self,
        message: str,
        history: list[dict[str, str]],
        profile: dict[str, Any] | None,
    ) -> str:
        system_prompt = build_system_prompt(profile, message)
        messages = [{"role": "system", "content": system_prompt}]
        for turn in history[-8:]:
            role = "assistant" if turn.get("role") == "assistant" else "user"
            messages.append({"role": role, "content": turn.get("content", "")})
        messages.append({"role": "user", "content": message})

        result = self.llm.create_chat_completion(messages=messages, max_tokens=512, temperature=0.6)
        return result["choices"][0]["message"]["content"].strip()


def _post_json(url: str, payload: dict[str, Any], headers: dict[str, str] | None = None, timeout: int = 60) -> dict[str, Any]:
    """Send an HTTP POST JSON request using standard library urllib."""
    req_headers = {"Content-Type": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=req_headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        safe_url = url.split("?", 1)[0]
        raise RuntimeError(f"HTTP {exc.code} from {safe_url}: {body}") from exc


class OllamaProvider(BaseAIProvider):
    """Connects to a local Ollama server (http://localhost:11434)."""

    provider_name = "ollama"

    def __init__(self, base_url: str, model_name: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.model_name = model_name

    def generate(
        self,
        message: str,
        history: list[dict[str, str]],
        profile: dict[str, Any] | None,
    ) -> str:
        system_prompt = build_system_prompt(profile, message)
        messages = [{"role": "system", "content": system_prompt}]
        for turn in history[-8:]:
            role = "assistant" if turn.get("role") == "assistant" else "user"
            messages.append({"role": role, "content": turn.get("content", "")})
        messages.append({"role": "user", "content": message})

        data = _post_json(
            f"{self.base_url}/api/chat",
            {"model": self.model_name, "messages": messages, "stream": False},
            timeout=90,
        )
        return data.get("message", {}).get("content", "").strip()


class OpenAICompatibleProvider(BaseAIProvider):
    """Connects to OpenAI, LM Studio, vLLM, Groq, or any OpenAI-compatible /chat/completions API."""

    provider_name = "openai"

    def __init__(self, base_url: str, api_key: str, model_name: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model_name = model_name

    def generate(
        self,
        message: str,
        history: list[dict[str, str]],
        profile: dict[str, Any] | None,
    ) -> str:
        system_prompt = build_system_prompt(profile, message)
        messages = [{"role": "system", "content": system_prompt}]
        for turn in history[-8:]:
            role = "assistant" if turn.get("role") == "assistant" else "user"
            messages.append({"role": role, "content": turn.get("content", "")})
        messages.append({"role": "user", "content": message})

        headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
        data = _post_json(
            f"{self.base_url}/chat/completions",
            {"model": self.model_name, "messages": messages, "temperature": 0.6, "max_tokens": 512},
            headers=headers,
        )
        return data["choices"][0]["message"]["content"].strip()


class GeminiProvider(BaseAIProvider):
    """Connects to Google Gemini REST API using GEMINI_API_KEY."""

    provider_name = "gemini"

    def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash") -> None:
        self.api_key = api_key
        self.model_name = model_name

    def generate(
        self,
        message: str,
        history: list[dict[str, str]],
        profile: dict[str, Any] | None,
    ) -> str:
        system_prompt = build_system_prompt(profile, message)
        contents: list[dict[str, Any]] = []
        for turn in history[-8:]:
            role = "model" if turn.get("role") == "assistant" else "user"
            contents.append({"role": role, "parts": [{"text": turn.get("content", "")}]})
        contents.append({"role": "user", "parts": [{"text": message}]})

        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model_name}:generateContent?key={self.api_key}"
        data = _post_json(
            url,
            {
                "system_instruction": {"parts": [{"text": system_prompt}]},
                "contents": contents,
                "generationConfig": {"temperature": 0.6, "maxOutputTokens": 512},
            },
        )
        candidates = data.get("candidates") or []
        if not candidates:
            raise RuntimeError("Gemini không trả về nội dung.")
        parts = candidates[0].get("content", {}).get("parts") or []
        return "".join(p.get("text", "") for p in parts).strip()


def load_provider() -> tuple[BaseAIProvider, str | None]:
    """Instantiate the configured AI provider from environment variables, falling back safely on error."""
    provider_type = os.getenv("MODEL_PROVIDER", "fallback").strip().lower()
    try:
        if provider_type == "transformers":
            model_path = os.getenv("LOCAL_MODEL_PATH", "").strip()
            if not model_path:
                raise ValueError("Chưa cấu hình LOCAL_MODEL_PATH cho provider transformers.")
            return TransformersProvider(model_path), None

        if provider_type == "llamacpp":
            gguf_path = os.getenv("GGUF_MODEL_PATH", "").strip()
            if not gguf_path:
                raise ValueError("Chưa cấu hình GGUF_MODEL_PATH cho provider llamacpp.")
            n_ctx = int(os.getenv("LLAMA_N_CTX", "4096"))
            n_gpu_layers = int(os.getenv("LLAMA_N_GPU_LAYERS", "0"))
            return LlamaCppProvider(gguf_path, n_ctx=n_ctx, n_gpu_layers=n_gpu_layers), None

        if provider_type == "ollama":
            base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
            model_name = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")
            return OllamaProvider(base_url, model_name), None

        if provider_type == "openai":
            base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
            api_key = os.getenv("OPENAI_API_KEY", "").strip()
            model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            return OpenAICompatibleProvider(base_url, api_key, model_name), None

        if provider_type == "gemini":
            api_key = os.getenv("GEMINI_API_KEY", "").strip()
            if not api_key:
                raise ValueError("Chưa cấu hình GEMINI_API_KEY cho provider gemini.")
            model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
            return GeminiProvider(api_key, model_name), None

        return FallbackProvider(), None
    except Exception as exc:
        return FallbackProvider(), f"Không thể khởi tạo '{provider_type}', đang dùng chế độ fallback: {exc}"
