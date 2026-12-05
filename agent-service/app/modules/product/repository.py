"""
操作数据库，对一个表的数据操作由于方法较多，都放一个类里面管理，要用就调用 就行
"""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.product.model import Product


class ProductRepository:
    """类属性"""
    def __init__(self,session:AsyncSession):
        self.session=session

    async def query_by_category(self,category:str | None=None):
            #SETECT *FROM "products"
            #WHERE status='active' AND category='medical'
            #ORDER BY ASC
            #使用动态sql，因为有时候参数不传
            #1.这是必定执行的sql
            conditions=[Product.status=="active"]
            #1.2如果category参数不为空，添加分类查询的条件
            if category:
                conditions.append(Product.category==category)
            #2.执行查询
            result=await self.session.scalars((#scalars()作用是“剥去外层包装，只提取核心数据对象”。
                select(Product)
                .where(*conditions)#*号是解包的意思
                .order_by(Product.id.asc())
            ))
            return result.all()
    """
    .all() 的作用非常直观：把查询出来的所有结果，打包成一个 Python 的“列表（List）”返回给你。
   不管你前面用的是 .execute() 还是 .scalars()，只要在最后加上 .all()，它就会把数据库里查到的所有数据一次性全部拿出来。"""