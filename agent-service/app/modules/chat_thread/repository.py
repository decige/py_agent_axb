from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.chat_thread.models import ChatThread


class ChatThreadRepository:
    def __init__(self,session:AsyncSession):
        self.session=session

    # async def add(self,title:str,uesr_id:int)->ChatThread:
    #         #实例化,填入数据
    #         chat_thread=ChatThread(user_id=uesr_id,title=title)
    #         self.session.add(chat_thread)
    #         return chat_thread
    #更纯粹，赋值交给service,调用这个add传入对象
    async def add(self, chat_thread:ChatThread):
        # 实例化,填入数据
        self.session.add(chat_thread)

