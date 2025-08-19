from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView, TokenObtainPairView
from api.views import createUserView, createNoteView, deleteNoteView
from django.conf.urls import include
from .test import testView
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/user/register", createUserView.as_view(), name="register"),
    path("api/token", TokenObtainPairView.as_view(), name="getJwt"),
    path("api/token/refresh", TokenRefreshView.as_view(), name="refreshJwt"),
    path("api/note/create", createNoteView.as_view(), name="create note"),
    path("api/note/delete", deleteNoteView.as_view(), name="delete note"),
    path("api/auth", include("rest_framework.urls")),
    path("api/", include("api.urls"))
]