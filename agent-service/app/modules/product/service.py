from requests import session
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.product.repository import ProductRepository


class ProductService:
    def __init__(self,session:AsyncSession):
        self.session = session
        # 拿到 session，再创建ProductRepository的实例化，用于拿到ProductRepository中的函数使用
        self.repository = ProductRepository(self.session)

    async def list_product(self,category:str| None = None):
        return await self.repository.query_by_category(category)

