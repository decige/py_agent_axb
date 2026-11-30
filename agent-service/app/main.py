#日志导入
import uvicorn
from fastapi import FastAPI
from app.core.logging import configure_logging,get_logger
#导入配置
from app.core.config import settings

configure_logging(settings.logging.level)#不写死
#获取日志记录器
logging=get_logger(__name__)

#初始化FastApi
app=FastAPI(
    title=settings.app.name,#标题，在.env中
    debug=settings.app.debug
)
#测试接口
@app.get("/healthy",summary="测试")
async def healthy()->dict[str,str]:
    #写个日志
    logging.info("测试接口正常")
    return {"status":"ok"}

if __name__ == "__main__":
    import sys
    uvicorn.run(
        "app.main:app",
        host=settings.app.host,
        port=settings.app.port,
        reload=False,
        )