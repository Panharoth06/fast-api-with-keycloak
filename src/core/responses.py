from typing import Any, Generic, Optional, TypeVar, Literal
from pydantic import BaseModel, Field

T = TypeVar("T")

class BaseApiResponse(BaseModel, Generic[T]):
    code: int = Field(..., example=0)
    msg: str = Field(..., example="Success")
    data: Optional[T] = Field(None, example=None)

class SuccessResponse(BaseApiResponse[T]):
    code: Literal[0] = 0
    msg: Literal["Success"] = "Success"

class ErrorResponse(BaseApiResponse[None]):
    code: int
    msg: str
    data: None = None

class DetailErrorResponse(ErrorResponse):
    detail: Optional[Any] = Field(None, example={"field": "email", "issue": "invalid format"})
