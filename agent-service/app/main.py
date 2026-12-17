#日志导入
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI,APIRouter,Request
from fastapi.logger import logger

from app.core.exceptions import ApplicationError
from app.core.logging import configure_logging,get_logger
#导入配置
from app.core.config import settings
from app.modules.chat_thread.excepyions import ChatThreadNotFound
from app.modules.product.router import router as product_router
from app.modules.chat_thread.router import router as chat_thread_router
configure_logging(settings.logging.level)#不写死
#获取日志记录器
logging=get_logger(__name__)
#初始化生命周期钩子
@asynccontextmanager
async def lifespan(app:FastAPI):
    logging.info("项目正在初始化")
    from app.infra.database import check_database, close_database
    try:
        #初始化，导入数据库管理函数，调用，完成初始化

        await check_database()

        yield#作用：把控制权交还给 FastAPI，让它开始接收和路由 HTTP 请求。此时你的代码会“暂停”在 yield 这里。
    finally:
        #关闭数据库连接池
        await close_database()
#初始化FastApi
app=FastAPI(
    title=settings.app.name,#标题，在.env中
    debug=settings.app.debug,
    lifespan=lifespan#初始化时调用
)
#挂载router
app.include_router(product_router)
app.include_router(chat_thread_router)
#测试接口
@app.get("/healthy",summary="测试")
async def healthy()->dict[str,str]:
    #写个日志
    logging.info("测试接口正常")
    return {"status":"ok"}

from fastapi.responses import JSONResponse
"""当接收到一个异常，记录异常logger，再返回结果JSONResponse"""
# 统一处理异常信息
@app.exception_handler(ApplicationError)#要捕获的异常类型
def handle_exception(request: Request, exc: ApplicationError):
    logger.error(f"处理异常，请求路径: {request.url}, 异常信息: {exc}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"code": exc.code, "message": exc.message}
    )


if __name__ == "__main__":
    import sys
    uvicorn.run(
        "app.main:app",
        host=settings.app.host,
        port=settings.app.port,
        reload=False,
        )