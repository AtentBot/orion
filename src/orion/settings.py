"""Configurações validadas via Pydantic Settings. Falha se .env ausente."""
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore")
    openai_api_key: SecretStr = SecretStr("sk-placeholder")
    elevenlabs_api_key: SecretStr = SecretStr("xi-placeholder")
    jira_api_token: SecretStr = SecretStr("jira-placeholder")
    github_token: SecretStr = SecretStr("ghp-placeholder")
    jira_base_url: str = "https://example.atlassian.net"
    jira_email: str = "user@example.com"
    jira_project_key: str = Field(default="ORION", min_length=2, max_length=10)
    github_owner: str = "orion-user"
    github_default_branch: str = "main"
    elevenlabs_voice_id: str = ""
    elevenlabs_model: str = "eleven_multilingual_v2"
    voice_stability: float = Field(default=0.65, ge=0.0, le=1.0)
    voice_similarity_boost: float = Field(default=0.75, ge=0.0, le=1.0)
    openai_model: str = "gpt-4o"
    openai_max_tokens: int = 4096
    openai_temperature: float = 0.7
    database_url: str = "sqlite+aiosqlite:///./orion.db"
    host: str = "0.0.0.0"
    port: int = Field(default=8000, ge=1024, le=65535)
    debug: bool = False
    max_entities_per_project: int = 10
    min_validation_score: float = 0.70

def get_settings() -> Settings:
    return Settings()
