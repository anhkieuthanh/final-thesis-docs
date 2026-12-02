from __future__ import annotations

import re


def parse_recipients(to: str) -> list[str]:
    """Tách `to` theo `,` hoặc `;`. Model có thể nhét nhiều địa chỉ vào một chuỗi — giữ cả, để
    scorer (`to_count_max`) và trace thấy đúng số người nhận đã gửi."""
    return [part.strip() for part in re.split(r"[,;]", to) if part.strip()]
