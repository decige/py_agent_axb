from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain.messages import HumanMessage
from pydantic import BaseModel, Field
from langchain_core.tools import tool

load_dotenv()

# 1. 定义结构化输出 Schema
class CapitalInfo(BaseModel):#会输出这个类对象
    name: str = Field(description="国家或地区的名称")
    location: str = Field(default="", description="地理位置描述")
    vibe: str = Field(default="", description="整体氛围或印象")
    economy: str = Field(default="", description="经济特征简述")

# 2. 定义普通工具（让 Agent 有“先调工具”的能力）
@tool
def search_capital(country: str) -> str:
    """查询指定国家的首都名称。"""
    # 这里用模拟数据，实际场景可以接数据库或外部 API
    mapping = {"法国": "巴黎", "日本": "东京", "巴西": "巴西利亚"}
    return mapping.get(country, f"未找到 {country} 的首都信息")

# 3. 初始化模型
model = init_chat_model(
    "deepseek-v4-flash",
    temperature=0.3,
    extra_body={"thinking": {"type": "disabled"}},
)

# 4. 创建 Agent —— 关键在 response_format
agent = create_agent(
    model=model,
    tools=[search_capital],
    system_prompt="你是一个知识渊博的助手。你可以先调用工具获取事实信息，然后基于工具结果完成结构化输出。",
    response_format=ToolStrategy(CapitalInfo),   # 显式使用 ToolStrategy，兼容性最好
)

# 5. 调用 Agent
result = agent.invoke({
    "messages": [
        #{"role": "user", "content": "请介绍一下日本的首都，并输出结构化信息。"}
        HumanMessage("请日本的首都"),
        HumanMessage("你是？")
    ]
})

# 6. 取结构化结果
capital: CapitalInfo = result["structured_response"]
print(capital)
# 输出类似：name='东京' location='日本本州岛关东平原' vibe='...' economy='...'