from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "StreamingAnomalyPipeline"
    target_throughput_events_sec: int = 100000
    target_latency_ms: float = 140.0
    false_positive_reduction: str = "83%"
    anomaly_threshold: float = 0.85

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
