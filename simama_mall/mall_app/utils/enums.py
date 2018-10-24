from enum import Enum, unique

@unique
class RetCode(Enum):
    Success = 1
    Error = -1
    NoMore = 2
    TokenError = 0
    RequireAppId = 3
    ParamError = 4,
    NotExist = 5,
    AuthError = 6,

@unique
class DictResult(Enum):
    Success = {
        "code": RetCode.Success.value,
        "message":"操作成功",
        "data": None
    }
    Error = {
        "code": RetCode.Error.value,
        "message":"操作失败",
        "data": None
    }
    NoMore = {
        "code": RetCode.NoMore.value,
        "message":"没有更多数据",
        "data": None
    }
    TokenError = {
        "code": RetCode.TokenError.value,
        "message": "请先登录",
        "data": None
    }
    RequireAppId = {
        "code": RetCode.RequireAppId.value,
        "message": "header缺少appId",
        "data": None
    }
    ParamError = {
        "code": RetCode.ParamError.value,
        "message": "参数有误",
        "data": None
    }
    NotExist = {
        "code": RetCode.NotExist.value,
        "message": "数据不存在",
        "data": None
    }
    AuthError = {
        "code": RetCode.AuthError.value,
        "message": "没有权限进行此操作",
        "data": None
    }