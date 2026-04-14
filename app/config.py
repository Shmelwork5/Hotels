from typing import Literal

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    MODE: Literal["DEV","TEST", "PROD"]
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str
    DATABASE_URL: str = Field(default="", exclude=True)  # поле будет вычислено

    @model_validator(mode="after")
    def get_database_url(self) -> "Settings":
        """Вычисляем DATABASE_URL после загрузки всех полей"""
        self.DATABASE_URL = (
            f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )
        return self

    TEST_DB_HOST:str
    TEST_DB_PORT:int
    TEST_DB_USER:str
    TEST_DB_PASSWORD:str
    TEST_DB_NAME:str
    TEST_DATABASE_URL: str = Field(default="", exclude=True)

    @model_validator(mode="after")
    def get_test_database_url(self) -> "Settings":
        """Вычисляем DATABASE_URL после загрузки всех полей"""
        self.TEST_DATABASE_URL = (
            f"postgresql+asyncpg://{self.TEST_DB_USER}:{self.TEST_DB_PASSWORD}"
            f"@{self.TEST_DB_HOST}:{self.TEST_DB_PORT}/{self.TEST_DB_NAME}"
        )
        return self

    SECRETKEY: str
    ALGORITM: str

    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_USER: str
    SMTP_PASSWORD: str

    REDIS_HOST: str
    REDIS_PORT: int

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }

settings = Settings()

