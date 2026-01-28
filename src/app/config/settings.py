from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    env: str = "development"
    llm_api_url: str | None = None
    llm_api_key: str | None = None
    log_level: str = "INFO"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }

settings = Settings()
