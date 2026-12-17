from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


# 根据当前文件定位仓库根目录，避免读取路径受终端启动目录影响。
PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",  # 根配置文件可以包含当前 Settings 未声明的其他字段。
        case_sensitive=False,  # 让 APP_NAME 等大写配置名匹配小写字段。
    )

    # 不设默认值，漏配或配置名拼错时会在创建对象时报错。
    app_name: str
    log_level: str
    database_url: str

    # 腾讯云对象存储（COS）配置：可选项，缺失时相关功能降级而不阻止启动。
    cos_secret_id: str = ""
    cos_secret_key: str = ""
    cos_region: str = "ap-guangzhou"
    cos_bucket: str = ""

    @property
    def cos_configured(self) -> bool:
        return bool(self.cos_secret_id and self.cos_secret_key and self.cos_bucket)

    cors_origins: str = "http://localhost:5173"

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


# 首次导入时读取配置并创建对象；同一进程内后续正常导入会复用它。
settings = Settings()
