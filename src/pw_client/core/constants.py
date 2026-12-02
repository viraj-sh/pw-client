CLIENT_SECRET="KjPXuAVfC5xbmgreETNMaL7z"
ORGID="5eb393ee95fab7468a79d189"

BASE_HEADERS: dict[str, str] = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.6",
    "cache-control": "no-cache",
    "connection": "keep-alive",
    "pragma": "no-cache",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "sec-gpc": "1",
    "user-agent": (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/148.0.0.0 Safari/537.36"
    ),
    "x-requested-with": "XMLHttpRequest",
    "sec-ch-ua": '"Chromium";v="148", "Brave";v="148", "Not/A)Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Linux"',
}

API_HEADERS: dict[str, str] = {
    **BASE_HEADERS,
    "client-id": ORGID,
    "client-type": "WEB",
    "content-type": "application/json",
    "randomid": "606c4ee7-f122-4445-b517-ce26330db6b0",
    "sec-fetch-site": "cross-site",
    "x-sdk-version": "0.0.25",
}

STATIC_HEADERS: dict[str, str] = {
    **BASE_HEADERS,
    "sec-fetch-site": "same-site",
}

BASE_PAYLOAD: dict[str, str] = {
    "organizationId": ORGID,
}

TOKEN_PAYLOAD_BASE: dict = {
    **BASE_PAYLOAD,
    "client_id": "system-admin",
    "client_secret": CLIENT_SECRET,
    "grant_type": "password",
    "latitude": 0,
    "longitude": 0,
}

def build_headers(*, token: str | None = None, static: bool = False) -> dict:
    if static:
        return STATIC_HEADERS
    headers = {**API_HEADERS}
    if token is not None:
        headers["Authorization"] = f"Bearer {token}"
    return headers
