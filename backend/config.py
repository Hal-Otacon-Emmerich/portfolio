from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    admin_username: str
    admin_password_hash: str
    jwt_secret: str
    database_url: str
    sql_echo: bool = False
    s3_endpoint: str
    s3_region: str
    s3_access_key: str
    s3_secret_key: str
    s3_bucket: str
    frontend_url: str = "http://localhost:5173"

settings = Settings()