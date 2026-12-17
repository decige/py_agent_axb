class ApplicationError(Exception):#父
    """定义异常基类"""
    #状态码
    #异常code
    #异常提示
    status_code:int=500
    code:str="ApplicationError"
    message:str="服务器错误"