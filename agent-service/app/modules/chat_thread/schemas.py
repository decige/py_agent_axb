#记得要继承BaseModel
from dataclasses import field
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class ChatThreadCreate(BaseModel):
    """创建参数
    """
    title:str=Field(default="新会话",min_length=1,max_length=200)
    @field_validator("title",mode="before")#这里的title是字段名，表示对这个字段效验
    @classmethod
    def normalize_title(cls,value:str)->str:
        return value.strip()

class ChatThreadResponse(BaseModel):
    """返回的响应"""
    id:UUID
    title:str
    created_at:datetime
    updated_at:datetime