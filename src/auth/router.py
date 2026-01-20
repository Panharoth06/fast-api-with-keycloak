from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from src.auth.schemas import Credentials, TokenResponse, UserInfo
from src.auth.services import AuthService
from src.core.responses import BaseApiResponse, SuccessResponse

router = APIRouter(prefix="/auth", tags=["auth"])
bearer_scheme = HTTPBearer() # accept JWT

class RefreshRequest(BaseModel):
    refresh_token: str

@router.post("/login", response_model=TokenResponse)
async def login(credentials: Credentials):
    return AuthService.login(
        credentials.username,
        credentials.password,
    )

@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(data: RefreshRequest):
    return AuthService.refresh(data.refresh_token)

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
):
    return AuthService.get_user_from_token(credentials.credentials)

@router.get("/me", response_model=BaseApiResponse[UserInfo])
async def me(user: UserInfo = Depends(get_current_user)):
    return SuccessResponse[UserInfo](data=user)
