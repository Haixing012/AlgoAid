from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # DeepSeek
    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_api_key: str = ""
    deepseek_model: str = "deepseek-chat"

    # Tavily
    tavily_api_key: str = ""

    # JWT
    jwt_secret_key: str = "algoaid-secret-key-change-in-production"
    jwt_algorithm: str = "HS256"

    # MySQL
    mysql_host: str = "47.119.20.247"
    mysql_port: int = 3308
    mysql_user: str = "AlgoAid"
    mysql_password: str = "JG5L3RM5Ehwk7Dkh"
    mysql_database: str = "AlgoAid"

    @property
    def database_url(self) -> str:
        return (
            f"mysql+asyncmy://{self.mysql_user}:{self.mysql_password}"
            f"@{self.mysql_host}:{self.mysql_port}/{self.mysql_database}"
        )

    class Config:
        env_file = ".env"
        env_prefix = ""


settings = Settings()
