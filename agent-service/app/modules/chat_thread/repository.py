from sqlalchemy import select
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
    async def list_by_user_id(self,user_id:int):
        #SELECT * FROM chat_threads WHERE user_id=1
        #根据user_id查询会话
        thread=await self.session.scalars(
            select(ChatThread).where(ChatThread.user_id==user_id)
            .order_by(
                ChatThread.updated_at.desc(),
        ChatThread.created_at.desc())
        )
        return thread.all()
#查询效验会话是否属于指定用户
    async def required_owner(self,user_id:int,id:str)->ChatThread:
        return await self.session.scalar(
            select(ChatThread)
            .where(ChatThread.id==id,ChatThread.user_id==user_id)
        )
    