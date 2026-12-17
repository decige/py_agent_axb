from app.core.exceptions import ApplicationError


class ChatThreadNotFound(ApplicationError):#此时就是子，ApplicationError是 父，当抛出的是ChatThreadNotFound会捕获子
    # 状态码
    # 异常code
    # 异常提示
    status_code: int = 400
    code: str = "ChatThreadNotFound"
    message: str = "会话不存在，请检查参数"