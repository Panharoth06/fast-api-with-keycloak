# src/auth/services.py

from fastapi import HTTPException, status
from keycloak.exceptions import KeycloakAuthenticationError
from src.config.keycloak import keycloak_openid
from src.auth.schemas import UserInfo, TokenResponse

class AuthService:
    @staticmethod
    def login(username: str, password: str) -> TokenResponse:
        try:
            token = keycloak_openid.token(
                username=username,
                password=password,
                grant_type="password",
            )

            return TokenResponse(
                access_token=token["access_token"],
                refresh_token=token["refresh_token"],
                expires_in=token["expires_in"],
                refresh_expires_in=token["refresh_expires_in"],
            )

        except KeycloakAuthenticationError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password",
            )

    @staticmethod
    def refresh(refresh_token: str) -> TokenResponse:
        try:
            token = keycloak_openid.refresh_token(refresh_token)

            return TokenResponse(
                access_token=token["access_token"],
                refresh_token=token["refresh_token"],
                expires_in=token["expires_in"],
                refresh_expires_in=token["refresh_expires_in"],
            )

        except Exception:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired refresh token",
            )

    @staticmethod
    def get_user_from_token(token: str) -> UserInfo:
        try:
            user = keycloak_openid.userinfo(token)
            return UserInfo(
                preferred_username=user["preferred_username"],
                email=user.get("email"),
                full_name=user.get("name"),
            )
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token",
            )
