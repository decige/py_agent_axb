from aiostream import await_
from fastapi import APIRouter, Header
from fastapi.params import Depends
from pydantic import BaseModel
from sqlalchemy import alias
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
#from sqlalchemy.sql.annotation import Annotated

from app.modules.chat_thread.models import ChatThread
from app.modules.chat_thread.schemas import ChatThreadResponse,ChatThreadCreate
from app.modules.chat_thread.service import ChatThreaService
from app.infra.database import get_session
router=APIRouter(prefix="/api/v1/chat-threads",tags=["会话管理的接口"])
def get_service(session:AsyncSession=Depends(get_session)):
    return ChatThreaService(session)
@router.post("",response_model=ChatThreadResponse)
async def create_chat_thread(
        request:ChatThreadCreate,
        user_id:Annotated[int ,Header(alias="x-user-id")],#没有默认值不能放最后
        #原始写法:参数类型=参数来源
        #user_id:int=Header(alias="x-user-id")
        #session:AsyncSession=Depends(get_session),#注意不要加括号，括号就直接调用了传入的是生成器
        service:ChatThreaService=Depends(get_service),
        #参数还要id,从前端请求头拿

):
            #1，获取session
            #拿到service的实例化
            # 需要session,通过get_session拿到，依赖注入原理，需要什么注入什么，在参数上写上session写上从哪里来
            #service=ChatThreaService(session)#会话需要多次调用 ，包装为函数get_service吧


            #2，执行业务
            return await service.add(user_id,request.title)
            #3，返回结果


@router.get("",response_model=list[ChatThreadResponse])#查询会话列表
async def list_by_user_id(
        user_id:Annotated[int ,Header(alias="x-user-id")],#没有默认值不能放最后
        service:ChatThreaService=Depends(get_service),
):
        return await service.list_by_user_id(user_id)

@router.patch("/{thread_id}",response_model=list[ChatThreadResponse])#查询会话列表
async def rename(
        thread_id: str,
        request:ChatThreadCreate,
        user_id: Annotated[int, Header(alias="X-User-Id")],  # 请求头 X-User-Id
        #参数 service 的类型是 ChatThreaService 的实例，它的来源是调用 get_service() 的返回值。
        # 相当service = ChatThreaService(session)
        service:ChatThreaService=Depends(get_service),
):
    return await service.rename(user_id, thread_id,request.title)