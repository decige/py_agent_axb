from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, HumanMessage,AIMessage,ToolMessage
from langchain_core.tools import tool
from langchain.agents import create_agent

from app.core.config import settings  # Pydantic settings 读取 env，存入 settings

# 1. 加载环境变量
load_dotenv()  # 读取 .env 文件，加入系统环境变量中


# 2. 定义工具，就是定义函数，给函数加装饰器 @tool
@tool
def get_weather(location: str):
    """查询指定location的天气"""
    return f"Current weather in {location} is sunny"


@tool
def square_root(x: float) -> float:
    """求x的平方根"""
    return x ** 0.5


# 3. 定义模型，默认初始化，只传名字即可，也可以加上模型自身的参数
model = init_chat_model(
    "deepseek-v4-flash",
    temperature=1.2,  # 可自行调整温度，如 0.1 更稳定
    extra_body={"thinking": {"type": "disabled"}},  # 对应截图里的关闭思考写法
)


# 4. 定义 Agent，绑定模型和工具
agent = create_agent(
    model=model,
    tools=[get_weather, square_root],
)


# 5. 调用 Agent
# role: "user" 表示用户提问；常见还有 "assistant"（AI回复）、"system"（系统设定）、"tool"（工具返回）
response = agent.invoke({
    "messages": [
        SystemMessage("你将扮演小团团来回答问题"),
        HumanMessage("你是谁？python的异步是啥async")

    ]
})

print(response)

# 通常最后一条就是最终回答
print("\n最终回答：", response["messages"][-1].content)