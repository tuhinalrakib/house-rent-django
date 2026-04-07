from django.shortcuts import render
from djoser.views import TokenCreateView
from rest_framework_simplejwt.tokens import RefreshToken
from django.conf import settings

# Create your views here.
class CustomJWTCreateView(TokenCreateView):
    def _action(self, serializer):
        response = super()._action(serializer)
        
        # get user
        user = serializer.user
        
        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)
        
        # 🍪 Set cookie
        response.set_cookie(
            key=settings.AUTH_COOKIE,
            value=access_token,
            httponly=settings.AUTH_COOKIE_HTTP_ONLY,
            secure=settings.AUTH_COOKIE_SECURE,
            samesite=settings.AUTH_COOKIE_SAMESITE,
        )
        
        # optionally remove token from body
        response.data = {"success": True}
        return response