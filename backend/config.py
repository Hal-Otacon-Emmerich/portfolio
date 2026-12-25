from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    admin_username: str
    admin_password_hash: str
    jwt_secret: str
    database_url: str
    sql_echo: bool = False

settings = Settings()