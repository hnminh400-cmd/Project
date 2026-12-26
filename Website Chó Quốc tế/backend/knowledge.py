"""Domain knowledge base and prompt builder for DogHub AI advisor."""

from __future__ import annotations

from typing import Any

REGION_LABELS: dict[str, str] = {
    "all": "Tất cả vùng miền",
    "bac": "Miền Bắc (4 mùa, có mùa lạnh)",
    "trung": "Miền Trung (nắng ấm, gió biển)",
    "nam": "Miền Nam (nhiệt đới ấm quanh năm)",
}

BUDGET_LABELS: dict[str, str] = {
    "all": "Chưa giới hạn",
    "low": "Dưới 5 triệu VNĐ",
    "mid": "5 - 10 triệu VNĐ",
    "high": "10 - 20 triệu VNĐ",
    "premium": "Trên 20 triệu VNĐ",
}

SPACE_LABELS: dict[str, str] = {
    "all": "Tất cả không gian",
    "apartment": "Chung cư nhỏ (< 50m²)",
    "townhouse": "Nhà phố vừa",
    "garden": "Nhà có sân vườn rộng",
}

TRAIT_LABELS: dict[str, str] = {
    "small": "Nhỏ con",
    "low-shed": "Ít rụng lông",
    "trainable": "Dễ huấn luyện",
    "kid-friendly": "Thân thiện trẻ em",
    "quiet": "Ít sủa",
    "heat-tolerant": "Chịu nóng tốt",
    "unique": "Độc đáo / Ấn tượng",
    "guard": "Trông nhà / Bảo vệ",
}

BREEDS: list[dict[str, Any]] = [
    {
        "id": "poodle",
        "name": "Toy Poodle",
        "subtitle": "Siêu nhỏ • Top 1 thông minh, ít rụng lông",
        "budgetLabel": "8 - 18 triệu",
        "budgetTiers": ["mid", "high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse", "garden"],
        "traits": ["small", "low-shed", "trainable", "kid-friendly", "heat-tolerant"],
        "summary": "Top 1 thông minh nhóm nhỏ, không mùi và ít rụng lông; hợp chung cư nhỏ, cần cắt tỉa lông 2–3 tháng/lần.",
    },
    {
        "id": "corgi",
        "name": "Pembroke Welsh Corgi",
        "subtitle": "Quốc dân 2026 • Thân thiện, năng động",
        "budgetLabel": "8 - 18 triệu",
        "budgetTiers": ["mid", "high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden", "apartment"],
        "traits": ["trainable", "kid-friendly"],
        "summary": "Giống chó quốc dân tại Việt Nam 2026, rất quấn chủ và thông minh nhưng rụng lông nhiều, dễ béo phì.",
    },
    {
        "id": "pug",
        "name": "Pug Mặt Xệ",
        "subtitle": "Nhỏ con • Ít sủa, hiền lành",
        "budgetLabel": "5 - 10 triệu",
        "budgetTiers": ["mid"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "kid-friendly", "quiet"],
        "heatWarning": "Mặt xệ dễ sốc nhiệt, cần phòng mát",
        "summary": "Tính cách hiền, ít vận động và rất dính người; hợp căn hộ nhưng cần vệ sinh kẽ mặt và giữ mát trưa hè.",
    },
    {
        "id": "shiba",
        "name": "Shiba Inu",
        "subtitle": "Sạch sẽ • Độc lập, ít sủa",
        "budgetLabel": "15 - 30 triệu",
        "budgetTiers": ["high", "premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden", "apartment"],
        "traits": ["quiet", "heat-tolerant"],
        "summary": "Rất sạch sẽ như mèo, ít sủa bậy nhưng tính độc lập cao và khó gọi về, cần xã hội hóa sớm.",
    },
    {
        "id": "golden",
        "name": "Golden Retriever",
        "subtitle": "Chó gia đình số 1 • Hiền hậu, thông minh",
        "budgetLabel": "8 - 25 triệu",
        "budgetTiers": ["high", "premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["trainable", "kid-friendly"],
        "summary": "Cỡ lớn, siêu hiền lành và tha thứ tốt cho người mới nuôi; lý tưởng cho nhà phố rộng hoặc sân vườn.",
    },
    {
        "id": "chihuahua",
        "name": "Chihuahua",
        "subtitle": "Siêu nhỏ (< 3kg) • Gọn gàng, trung thành",
        "budgetLabel": "5 - 15 triệu",
        "budgetTiers": ["low", "mid"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "low-shed", "heat-tolerant"],
        "summary": "Kích thước siêu nhỏ gọn, ít rụng lông và hợp chung cư, nhưng dễ lạnh, nhạy cảm đường huyết và hay sủa.",
    },
    {
        "id": "bichon",
        "name": "Bichon Frise",
        "subtitle": "Không rụng lông • Trắng bồng bềnh, vui vẻ",
        "budgetLabel": "8 - 18 triệu",
        "budgetTiers": ["mid", "high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "low-shed", "kid-friendly", "quiet"],
        "summary": "Nhóm lông không rụng phù hợp người nhạy cảm dị ứng, tính tình dịu dàng và sạch sẽ trong căn hộ.",
    },
    {
        "id": "french_bulldog",
        "name": "French Bulldog (Bò Pháp)",
        "subtitle": "Mặt dẹt • Ít sủa, hợp người bận rộn",
        "budgetLabel": "18 - 35 triệu",
        "budgetTiers": ["high", "premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "low-shed", "quiet", "kid-friendly"],
        "heatWarning": "Mặt dẹt dễ ngạt thở & sốc nhiệt, cần điều hòa",
        "summary": "Ít sủa và ngủ nhiều nên hợp người bận rộn, nhưng chi phí y tế hô hấp và da liễu cao, cần điều hòa mát.",
    },
    {
        "id": "husky",
        "name": "Siberian Husky",
        "subtitle": "Lông kép dày • Năng động, hay chạy trốn",
        "budgetLabel": "5 - 15 triệu",
        "budgetTiers": ["mid", "high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["kid-friendly"],
        "heatWarning": "Lông dày, nóng dễ sốc nhiệt",
        "summary": "Tính cách vui nhộn, hiền với người nhưng rụng lông rất nhiều, cần không gian lớn và môi trường mát mẻ.",
    },
    {
        "id": "beagle",
        "name": "Beagle",
        "subtitle": "Cỡ nhỏ-vừa • Mũi nhạy, hiếu động",
        "budgetLabel": "5 - 15 triệu",
        "budgetTiers": ["low", "mid"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["low-shed", "trainable", "kid-friendly", "heat-tolerant"],
        "summary": "Khỏe mạnh, lông ngắn dễ vệ sinh và thân thiện trẻ em, nhưng cần vận động nhiều và kiểm soát cân nặng.",
    },
    {
        "id": "pomeranian",
        "name": "Pomeranian (Phốc Sóc)",
        "subtitle": "Siêu nhỏ • Lông bồng bềnh, lanh lợi",
        "budgetLabel": "7 - 25 triệu",
        "budgetTiers": ["mid", "high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "trainable", "kid-friendly"],
        "summary": "Ngoại hình nhỏ xinh, thông minh và nhí nhảnh, nhưng hay sủa và cần chải lông hằng ngày để tránh rối.",
    },
    {
        "id": "dachshund",
        "name": "Dachshund (Lạp Xưởng)",
        "subtitle": "Nhỏ gọn • Lông sát sạch sẽ",
        "budgetLabel": "5 - 10 triệu",
        "budgetTiers": ["mid"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "low-shed", "heat-tolerant"],
        "summary": "Thân dài chân ngắn đáng yêu, lông sát rất ít rụng và sạch sẽ, cần hạn chế leo cầu thang bảo vệ cột sống.",
    },
    {
        "id": "labrador",
        "name": "Labrador Retriever",
        "subtitle": "Cỡ lớn • Hòa đồng, siêu dễ huấn luyện",
        "budgetLabel": "7 - 20 triệu",
        "budgetTiers": ["mid", "high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["low-shed", "trainable", "kid-friendly", "heat-tolerant"],
        "summary": "Tính cách hòa đồng hàng đầu, dễ huấn luyện, lông ngắn dễ chăm nhưng cần kiểm soát ăn uống tránh béo phì.",
    },
    {
        "id": "chowchow",
        "name": "Chow Chow",
        "subtitle": "Điềm tĩnh • Lông xù dày, độc lập",
        "budgetLabel": "10 - 20 triệu",
        "budgetTiers": ["high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["quiet"],
        "heatWarning": "Nguy cơ sốc nhiệt cao, cần phòng mát",
        "summary": "Ít sủa và giữ khoảng cách điềm đạm, nhưng bộ lông kép rất dày khiến giống này nhạy cảm cao với nắng nóng đô thị.",
    },
    {
        "id": "cavalier",
        "name": "Cavalier King Charles",
        "subtitle": "Cỡ nhỏ • Dịu dàng, yên tĩnh",
        "budgetLabel": "10 - 20 triệu",
        "budgetTiers": ["high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "kid-friendly", "quiet", "trainable"],
        "heatWarning": "Cần giữ mát khi trời oi bức",
        "summary": "Rất dịu dàng, ít sủa và quấn người, hợp căn hộ chung cư nhưng cần giữ mát và khám tim mạch định kỳ.",
    },
    {
        "id": "samoyed",
        "name": "Samoyed",
        "subtitle": "Lông trắng dày • Thân thiện, vui tươi",
        "budgetLabel": "15 - 40 triệu",
        "budgetTiers": ["high", "premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["kid-friendly", "trainable"],
        "heatWarning": "Rụng lông nhiều, cần điều hòa mùa nóng",
        "summary": "Nổi tiếng với nụ cười thân thiện, đòi hỏi không gian thoáng mát, chải lông hằng ngày và spa định kỳ.",
    },
    {
        "id": "yorkshire",
        "name": "Yorkshire Terrier (Yorkie)",
        "subtitle": "Siêu nhỏ (< 3kg) • Lông như tóc, ít rụng",
        "budgetLabel": "10 - 30 triệu",
        "budgetTiers": ["high", "premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "low-shed", "kid-friendly"],
        "summary": "Lông dài mượt như tóc người và cực kỳ ít rụng (hypoallergenic), hợp căn hộ nhưng cần cắt tỉa định kỳ.",
    },
    {
        "id": "maltese",
        "name": "Maltese",
        "subtitle": "Siêu nhỏ (< 3kg) • Trắng tinh, ít sủa",
        "budgetLabel": "8 - 20 triệu",
        "budgetTiers": ["mid", "high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "low-shed", "quiet", "kid-friendly"],
        "summary": "Dịu dàng, rất dính người và ít sủa, phù hợp chung cư; cần chải lông hằng ngày và lau vùng mắt thường xuyên.",
    },
    {
        "id": "border_collie",
        "name": "Border Collie",
        "subtitle": "Cỡ vừa • Thông minh số 1 thế giới",
        "budgetLabel": "8 - 20 triệu",
        "budgetTiers": ["high"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["trainable", "kid-friendly"],
        "summary": "Xếp hạng 1 trí thông minh loài chó, cực kỳ năng động và hợp thể thao ngoài trời; cần vận động nhiều mỗi ngày.",
    },
    {
        "id": "german_shepherd",
        "name": "German Shepherd (Béc-giê)",
        "subtitle": "Cỡ lớn • Trông nhà & bảo vệ chuẩn mực",
        "budgetLabel": "8 - 30 triệu",
        "budgetTiers": ["high", "premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["trainable", "kid-friendly", "guard"],
        "summary": "Trung thành, thông minh và bảo vệ gia đình tuyệt vời; cần sân rộng, huấn luyện bài bản và xã hội hóa sớm.",
    },
    {
        "id": "alaskan",
        "name": "Alaskan Malamute",
        "subtitle": "Cỡ lớn • Lông dày, hiền hòa",
        "budgetLabel": "10 - 30 triệu",
        "budgetTiers": ["high", "premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["kid-friendly", "unique", "guard"],
        "heatWarning": "Lông rất dày, cần điều hòa 24/7 ở miền Nam",
        "summary": "To lớn, hiền với người và rất ấn tượng; phù hợp khí hậu mát miền Bắc hoặc nhà có điều hòa liên tục.",
    },
    {
        "id": "cane_corso",
        "name": "Cane Corso",
        "subtitle": "Giants 2026 • Uy nghi, vệ sĩ bản năng",
        "budgetLabel": "20 - 60 triệu",
        "budgetTiers": ["premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["quiet", "trainable", "low-shed", "unique", "guard"],
        "summary": "Giống chó khổng lồ cao cấp, ít sủa và bảo vệ gia đình bản năng; cần chủ có kinh nghiệm và chi phí y tế tốt.",
    },
    {
        "id": "english_bulldog",
        "name": "English Bulldog (Bulldog Anh)",
        "subtitle": "Đặc biệt • Ngầu, điềm tĩnh, ít vận động",
        "budgetLabel": "20 - 60 triệu",
        "budgetTiers": ["premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["apartment", "townhouse"],
        "traits": ["small", "quiet", "kid-friendly", "low-shed", "unique"],
        "heatWarning": "Mặt dẹt dễ sốc nhiệt, cần điều hòa 24/7",
        "summary": "Ngoại hình ngầu và rất trung thành, ít vận động; cần điều hòa mát và chăm sóc kỹ kẽ da, hô hấp.",
    },
    {
        "id": "doberman",
        "name": "Doberman Pinscher",
        "subtitle": "Vệ sĩ thể thao • Thông minh, bám chủ",
        "budgetLabel": "12 - 35 triệu",
        "budgetTiers": ["high", "premium"],
        "regions": ["bac", "trung", "nam"],
        "spaces": ["townhouse", "garden"],
        "traits": ["trainable", "low-shed", "kid-friendly", "unique", "guard"],
        "summary": "Thân hình thể thao thanh thoát, lông sát dễ chăm và bảo vệ chủ xuất sắc; cần vận động và giữ ấm mùa lạnh.",
    },
]

BREED_ALIASES: dict[str, list[str]] = {
    "poodle": ["poodle", "toy poodle"],
    "corgi": ["corgi", "pembroke"],
    "pug": ["pug", "mặt xệ"],
    "shiba": ["shiba", "shiba inu"],
    "golden": ["golden", "retriever"],
    "chihuahua": ["chihuahua"],
    "bichon": ["bichon", "frise"],
    "french_bulldog": ["french bulldog", "bò pháp", "bull pháp"],
    "husky": ["husky", "siberian"],
    "beagle": ["beagle"],
    "pomeranian": ["pomeranian", "phốc sóc", "phoc soc"],
    "dachshund": ["dachshund", "lạp xưởng", "lap xuong"],
    "labrador": ["labrador"],
    "chowchow": ["chow chow", "chowchow"],
    "cavalier": ["cavalier", "king charles"],
    "samoyed": ["samoyed"],
    "yorkshire": ["yorkshire", "yorkie"],
    "maltese": ["maltese"],
    "border_collie": ["border collie", "collie"],
    "german_shepherd": ["german shepherd", "béc-giê", "bec gie", "béc giê"],
    "alaskan": ["alaskan", "malamute", "alaska"],
    "cane_corso": ["cane corso", "corso"],
    "english_bulldog": ["english bulldog", "bulldog anh"],
    "doberman": ["doberman", "pinscher"],
}


def filter_matching_breeds(profile: dict[str, Any] | None) -> list[dict[str, Any]]:
    """Filter breeds matching the user's current frontend profile."""
    if not profile:
        return BREEDS[:6]

    region = profile.get("region", "all")
    if region not in {"all", "bac", "trung", "nam"}:
        region = "all"
    budget = profile.get("budget", "all")
    space = profile.get("space", "all")
    traits = set(profile.get("traits") or [])

    matches: list[dict[str, Any]] = []
    for breed in BREEDS:
        if region != "all" and not breed_matches_region(breed, region):
            continue
        if budget != "all" and budget not in breed["budgetTiers"]:
            continue
        if space != "all" and space not in breed["spaces"]:
            continue
        if traits and not traits.issubset(set(breed["traits"])):
            continue
        matches.append(breed)
    return matches


def find_mentioned_breeds(text: str) -> list[dict[str, Any]]:
    """Find any breeds explicitly mentioned in the user message."""
    lower = text.lower()
    found: list[dict[str, Any]] = []
    for breed in BREEDS:
        aliases = BREED_ALIASES.get(breed["id"], [])
        if breed["name"].lower() in lower or any(alias in lower for alias in aliases):
            found.append(breed)
    return found


def breed_matches_region(breed: dict[str, Any], region: str) -> bool:
    """Apply practical climate suitability on top of the catalog region data."""
    breed_id = breed["id"]

    northern_sensitive = {"alaskan", "samoyed", "husky", "chowchow"}
    hot_sensitive = {
        "pug",
        "french_bulldog",
        "english_bulldog",
        "cavalier",
    }

    if breed_id in northern_sensitive:
        return region == "bac"
    if breed_id in hot_sensitive:
        return region in {"bac", "trung"}
    return region in breed.get("regions", [])


def build_system_prompt(profile: dict[str, Any] | None, user_message: str) -> str:
    """Build a grounded Vietnamese system prompt with profile and breed context."""
    profile = profile or {}
    region_text = REGION_LABELS.get(profile.get("region", "all"), "Tất cả vùng miền")
    budget_text = BUDGET_LABELS.get(profile.get("budget", "all"), "Chưa giới hạn")
    space_text = SPACE_LABELS.get(profile.get("space", "all"), "Tất cả không gian")
    raw_traits = profile.get("traits") or []
    traits_text = ", ".join(TRAIT_LABELS.get(t, t) for t in raw_traits) if raw_traits else "Chưa chọn tiêu chí riêng"
    selected_breed = profile.get("selectedBreed") or "Chưa chọn giống cụ thể"

    mentioned = find_mentioned_breeds(user_message)
    matched = filter_matching_breeds(profile)
    context_breeds: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for breed in mentioned + matched[:6]:
        if breed["id"] not in seen_ids:
            seen_ids.add(breed["id"])
            context_breeds.append(breed)

    breed_lines = []
    for b in context_breeds:
        traits_str = ", ".join(TRAIT_LABELS.get(t, t) for t in b["traits"])
        warn_str = f" | Cảnh báo nhiệt: {b['heatWarning']}" if b.get("heatWarning") else ""
        breed_lines.append(
            f"- {b['name']} ({b['subtitle']}): Giá {b['budgetLabel']}; Không gian {', '.join(b['spaces'])}; "
            f"Đặc điểm: {traits_str}{warn_str}. Mô tả: {b['summary']}"
        )

    return (
        "Bạn là Chuyên gia Tư vấn Thú cưng của DogHub tại Việt Nam. "
        "Hãy trả lời bằng tiếng Việt tự nhiên, thân thiện, thực tế và ngắn gọn (khoảng 3–6 câu hoặc gạch đầu dòng dễ đọc). "
        "Luôn ưu tiên thông tin phù hợp khí hậu Việt Nam (Bắc/Trung/Nam), chi phí bằng VNĐ, lịch tiêm phòng chuẩn "
        "(tẩy giun 2-4-6-8 tuần; 3 mũi 5/7 bệnh từ 6-8 tuần cách nhau 3-4 tuần; dại lúc 12 tuần) và cảnh báo sốc nhiệt với giống lông dày hoặc mặt xệ.\n\n"
        f"Hồ sơ hiện tại của khách:\n"
        f"- Vùng miền: {region_text}\n"
        f"- Kinh phí: {budget_text}\n"
        f"- Không gian sống: {space_text}\n"
        f"- Tiêu chí ưu tiên: {traits_text}\n"
        f"- Giống đang chọn: {selected_breed}\n\n"
        "Dữ liệu giống chó liên quan trong hệ thống DogHub:\n"
        + ("\n".join(breed_lines) if breed_lines else "- Chưa có giống khớp hoàn toàn, hãy gợi ý phương án gần nhất.")
    )


def rule_based_reply(text: str, profile: dict[str, Any] | None = None) -> str:
    """Deterministic Vietnamese reply used when no LLM model is configured or available."""
    lower = text.lower()
    mentioned = find_mentioned_breeds(text)
    if mentioned:
        b = mentioned[0]
        space_map = {"apartment": "chung cư nhỏ", "townhouse": "nhà phố vừa", "garden": "nhà có sân vườn"}
        spaces_text = ", ".join(space_map.get(s, s) for s in b["spaces"])
        traits_text = ", ".join(TRAIT_LABELS.get(t, t) for t in b["traits"])
        heat_note = f" Lưu ý khí hậu: {b['heatWarning']}." if b.get("heatWarning") else ""
        return (
            f"{b['name']} ({b['subtitle']}) có mức kinh phí đón bé khoảng {b['budgetLabel']}, "
            f"phù hợp không gian: {spaces_text}. Điểm nổi bật: {traits_text}. {b['summary']}{heat_note}"
        )

    if "tiêm" in lower or "tẩy giun" in lower:
        return (
            "Bé cún con cần tẩy giun định kỳ lúc 2, 4, 6, 8 tuần tuổi, sau đó tiêm mũi 5 hoặc 7 bệnh lúc 6–8 tuần "
            "và nhắc lại sau mỗi 3–4 tuần (đủ 3 mũi), kèm mũi dại lúc 12 tuần tuổi."
        )
    if any(k in lower for k in ("20 triệu", "trên 20", "cao cấp", "độc đáo", "ấn tượng")):
        premium = [b for b in BREEDS if "premium" in b["budgetTiers"] or "unique" in b["traits"]][:5]
        names = ", ".join(f"{b['name']} ({b['budgetLabel']})" for b in premium)
        return (
            f"Ở phân khúc trên 20 triệu hoặc các giống độc đáo, ấn tượng, bạn có thể tham khảo: {names}. "
            "Bạn nên cân nhắc thêm không gian vận động và điều kiện phòng mát cho từng giống nhé."
        )
    if "bảo vệ" in lower or "trông nhà" in lower:
        guards = [b for b in BREEDS if "guard" in b["traits"]]
        names = ", ".join(f"{b['name']} ({b['budgetLabel']})" for b in guards)
        return (
            f"Nhóm giống chó quốc tế có bản năng trông nhà, bảo vệ tốt gồm: {names}. "
            "Các bé này cần không gian rộng và huấn luyện xã hội hóa bài bản từ nhỏ."
        )
    if "rụng lông" in lower or "chung cư" in lower:
        apt = [b for b in BREEDS if "apartment" in b["spaces"] and "low-shed" in b["traits"]][:5]
        names = ", ".join(b["name"] for b in apt)
        return (
            f"Với không gian chung cư và tiêu chí ít rụng lông, các giống phù hợp nhất gồm: {names}. "
            "Trong đó Toy Poodle là lựa chọn số 1 vì lông xoăn không rụng theo mùa và gần như không có mùi hôi."
        )
    if "trẻ em" in lower or "gia đình" in lower:
        fam = [b for b in BREEDS if "kid-friendly" in b["traits"]][:5]
        names = ", ".join(b["name"] for b in fam)
        return f"Nếu nhà có trẻ nhỏ, bạn nên ưu tiên các giống hiền lành, thân thiện như: {names}."
    if "nóng" in lower or "miền nam" in lower:
        heat = [b for b in BREEDS if "heat-tolerant" in b["traits"]][:5]
        names = ", ".join(b["name"] for b in heat)
        return (
            "Ở khí hậu nắng nóng, bạn nên cho cún uống đủ nước mát, tránh dắt đi dạo lúc 11h–15h, giữ chỗ nằm thoáng gió "
            f"và cân nhắc các giống chịu nhiệt tốt như: {names}."
        )

    matched = filter_matching_breeds(profile)[:4]
    suggestion = f" Một số giống đang khớp hồ sơ của bạn: {', '.join(b['name'] for b in matched)}." if matched else ""
    profile = profile or {}
    return (
        f"Cảm ơn câu hỏi của bạn! Dựa trên hồ sơ hiện tại ({REGION_LABELS.get(profile.get('region', 'all'))}, "
        f"{BUDGET_LABELS.get(profile.get('budget', 'all'))}, {SPACE_LABELS.get(profile.get('space', 'all'))}), "
        "bạn nên ưu tiên các giống dễ thích nghi, lên lịch tiêm phòng đầy đủ và chuẩn bị ngân sách dự phòng y tế "
        f"khoảng 1–2 triệu/tháng.{suggestion}"
    )
