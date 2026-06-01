import random
import string
from datetime import datetime, timezone, timedelta


class LinkStorage:
    def __init__(self):
        self._links: dict[str, dict] = {}

    def create(self, original_url: str, custom_code: str | None, ttl_seconds: int | None) -> dict:
        code = custom_code or self._generate_code()

        if code in self._links:
            raise ValueError("Code already exists")

        now = datetime.now(timezone.utc) 
        expires_at = now + timedelta(seconds=ttl_seconds) if ttl_seconds else None

        link = {
            "original_url": str(original_url),
            "short_code": code,
            "created_at": now,
            "expires_at": expires_at,
        }
        self._links[code] = link
        return link

    def get(self, code: str) -> dict | None:
        return self._links.get(code)

    def is_expired(self, code: str) -> bool:
        link = self._links.get(code)
        if link and link["expires_at"]:
            return datetime.now(timezone.utc)  > link["expires_at"]
        return False

    def _generate_code(self) -> str:
        symbols = string.ascii_letters + string.digits
        code = ""
        for _ in range(6):
            code += random.choice(symbols)
        return code


link_storage = LinkStorage()