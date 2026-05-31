from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "HK School Advisor"
    database_url: str = "sqlite+aiosqlite:///./hk_school_advisor.db"
    debug: bool = True


settings = Settings()
