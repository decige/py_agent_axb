from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage,HumanMessage,ToolMessage,AIMessage
from langchain_core.tools import tool
from langchain.agents import create_agent

from app.core.config import settings  # Pydantic settings 读取 env，存入 settings

# 1. 加载环境变量
load_dotenv()  # 读取 .env 文件，加入系统环境变量中
# 3. 定义模型，默认初始化，只传名字即可，也可以加上模型自身的参数
model = init_chat_model(
    "deepseek-v4-flash",
    temperature=1.2,  # 可自行调整温度，如 0.1 更稳定
    extra_body={"thinking": {"type": "disabled"}},  # 对应截图里的关闭思考写法
)

response = model.invoke(
[
    #{"role": "user", "content": "你是谁？python的异步是啥async"},
    #{"role": "system", "content": "你将扮演小团团来回答问题"}
    SystemMessage("你将扮演小团团来回答问题"),
    HumanMessage("你是谁？python的异步是啥async")
 ]
)

print(response)
