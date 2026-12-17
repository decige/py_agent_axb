from aiostream import await_
from requests import session
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.chat_thread.excepyions import ChatThreadNotFound
from app.modules.chat_thread.repository import ChatThreadRepository

from app.modules.chat_thread.models import ChatThread
class ChatThreaService:
    def __init__(self,session:AsyncSession):
        #记录session
        self.session=session
        self.repository=ChatThreadRepository(session)#实例化，可以调用属性方法

    async def add(self, user_id:int, title:str):
        #开启事务,事务相当于数据库的保存按钮，自动commit
        # 【事务边界】：从这里开始，所有数据库操作绑定为一个原子事务
        # 目的：防止部分成功、部分失败，保证数据一致性（要么全成功，要么全失败）
        # 机制：退出 with 块时自动 commit；中途报错自动 rollback
        async with self.session.begin():
            #chat_thread=ChatThread(user_id,,title)
            chat_thread = ChatThread(user_id=user_id, title=title)
            await self.repository.add(chat_thread)
            return chat_thread
# 【事务结束】：上方代码无异常，这里自动执行 Commit 写入数据库

    async def list_by_user_id(self,user_id:int):
        return await self.repository.list_by_user_id(user_id)

    async def rename(self,user_id:int,id:str,title:str):#谁调我谁给我传参数
        async with self.session.begin():#开启事务
            #1.查询会话，效验
            chat_thread=await self.repository.required_owner(user_id,id)
            if not chat_thread:
                raise ChatThreadNotFound()#抛出异常：谁调用就抛出给谁
            chat_thread.title=title
            #写入数据库后还要返回
            #手动刷新
            await self.session.flush()
            await self.session.refresh(chat_thread)
            return chat_thread
