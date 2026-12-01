from dotenv import load_dotenv
from functools import lru_cache
from pydantic_settings import BaseSettings , SettingsConfigDict

load_dotenv()

class AppConfig(BaseSettings):
    aws_region:str = "us-east-1"
    aws_access_key_id:str=""
    aws_secret_access_key:str=""
    s3_bucket:str=""
    database_url:str = ""
    bedrock_embed_model:str = ""
    bedrock_chat_model:str = ""
    embed_dim:int = 1024
    max_upload_bytes:int = 10485760
    pinecone_api_key:str = ""
    pinecone_index_name:str = ""
    pinecode_cloud:str = "aws"
    pinecone_region:str = "us-east-1"
    pinecone_ready_timeout:int=180
    pinecone_index_host:str = ""
    min_relevance:float=0.25
    hitl_enabled:bool = True
    model_config = SettingsConfigDict(env_file=".env", extra='ignore')


@lru_cache()
def settings() -> AppConfig:
    return AppConfig()