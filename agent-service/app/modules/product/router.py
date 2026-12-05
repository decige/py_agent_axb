"""
负责接收请求，效验参数，把请求交给service，格式化返回结果
拿到 service处理好的结果后，把它按照预先定义好的响应模型打包成 JSON，返回给前端。
"""
from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database import get_session
from app.modules.product.service import ProductService
from app.modules.product.schemas import ProductResponse

router=APIRouter(prefix="/api/v1/products",tags=["产品管理的相关接口"])

@router.get("",response_model=list[ProductResponse])
async def list_products(category:str|None = None,session:AsyncSession=Depends(get_session)):
    #1.创建service（实例化）
    service=ProductService(session)

    #2.调用service查询方法，将参数传入
    products=await service.list_product(category)
    return products