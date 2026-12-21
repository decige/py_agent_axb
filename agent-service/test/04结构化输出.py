"""定义BaseModel类，约束"""
"""
1.读取环境变量
2.初始化模型
3.定义BaseModel类，约束输出结果
4.用模型绑定BaseModel
5.调用模型，完成结构化输出
"""
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage,HumanMessage,ToolMessage,AIMessage
from langchain_core.tools import tool
from langchain.agents import create_agent

from app.core.config import settings  # Pydantic settings 读取 env，存入 settings

# 1. 加载环境变量
load_dotenv()  # 读取 .env 文件，加入系统环境变量中
# 2. 定义模型，默认初始化，只传名字即可，也可以加上模型自身的参数
model = init_chat_model(
    "deepseek-v4-flash",
    temperature=1.2,  # 可自行调整温度，如 0.1 更稳定
    extra_body={"thinking": {"type": "disabled"}},  # 对应截图里的关闭思考写法
)
#3.定义BaseModel类，约束模型输出，同时封装模型要输出的数据
from pydantic import BaseModel,Field
class CapitalInfo(BaseModel):
    name: str = Field(description="国家或地区的名称")
    location: str = Field(default="", description="地理位置描述")
    vibe: str = Field(default="", description="整体氛围或印象")
    economy: str = Field(default="", description="经济特征简述")

#4。将BaseModel类与模型绑定
structured_model = model.with_structured_output(CapitalInfo)

response = structured_model.invoke([
    SystemMessage("你是一个知识渊博的助手。"),
    HumanMessage("请介绍日本的首都，并输出结构化信息。"),
])
print(response)
