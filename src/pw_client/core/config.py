from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix = "PW_", extra="ignore", env_file=".env", env_file_encoding="utf8", env_ignore_empty=True)

    # External API
    base_url: str = "https://api.penpencil.co"

    # HTTP Client
    http_connect_timeout: float = 10.0
    http_read_timeout: float = 120.0
    http_write_timeout: float = 120.0
    http_pool_timeout: float = 30.0
    http_max_connections: int = 20
    http_max_keepalive: int = 20
    http_keepalive_expiry: float = 120.0
    http_retries: int = 2

    # API
    api_host: str = "127.0.0.1"
    api_port: int = 38419
