# DogHub AI Consultation Backend (Python)

Thư mục `backend/` cung cấp máy chủ API bằng **FastAPI** để gắn mô hình AI của bạn vào **Chat box tư vấn DogHub** (`page/index.html`).

## Cấu trúc thư mục

- `app.py`: Khởi tạo API `/api/health`, `/api/breeds`, `/api/chat` và phục vụ tĩnh thư mục `page/` và `asset/`.
- `ai_engine.py`: Bộ adapter hỗ trợ nhiều nguồn mô hình AI:
  - `transformers`: Chạy mô hình Hugging Face cục bộ trong `backend/models/<ten-model>`.
  - `llamacpp`: Chạy tệp `.gguf` đặt trong `backend/models/`.
  - `ollama`: Kết nối Ollama chạy cục bộ (`http://localhost:11434`).
  - `openai`: Kết nối OpenAI, LM Studio, vLLM, Groq hoặc API chuẩn OpenAI.
  - `gemini`: Kết nối trực tiếp Gemini API bằng `GEMINI_API_KEY`.
  - `fallback`: Bộ trả lời cục bộ theo dữ liệu 24 giống chó của DogHub (chạy ngay không cần tải model).
- `knowledge.py`: Dữ liệu 24 giống chó và bộ tạo system prompt theo vùng miền, kinh phí, không gian sống, tiêu chí người dùng đã chọn.
- `models/`: Đặt thư mục mô hình Hugging Face hoặc tệp `.gguf` của bạn vào đây.

## Hướng dẫn cài đặt và chạy

1. Cài Python 3.10+ (khuyến nghị tạo môi trường ảo):

```powershell
cd "g:\Website Chó Quốc tế\backend"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Tạo tệp cấu hình `.env` từ mẫu:

```powershell
Copy-Item .env.example .env
```

3. Chọn cách gắn mô hình AI trong `.env`:
   - **Thử nhanh ngay lập tức:** giữ `MODEL_PROVIDER=fallback`.
   - **Bỏ mô hình `.gguf` vào `backend/models/`:** cài `pip install llama-cpp-python`, đặt `MODEL_PROVIDER=llamacpp` và trỏ `GGUF_MODEL_PATH=./models/ten-file.gguf`.
   - **Bỏ mô hình Hugging Face vào `backend/models/`:** cài `transformers`, `torch`, `accelerate`, đặt `MODEL_PROVIDER=transformers` và trỏ `LOCAL_MODEL_PATH=./models/ten-thu-muc`.
   - **Dùng Ollama / Gemini / OpenAI:** điền `MODEL_PROVIDER` và khóa/tên mô hình tương ứng trong `.env`.

4. Chạy server backend:

```powershell
uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```

5. Mở trình duyệt tại `http://127.0.0.1:8000` (hoặc mở `page/index.html` trực tiếp, chat box sẽ tự động gọi tới `http://127.0.0.1:8000/api/chat`).
