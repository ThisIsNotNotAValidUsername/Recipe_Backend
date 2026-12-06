from django.contrib import admin
from django.urls import path, include
from .views import api_test
from recipes.views import create_player, player_detail

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/test/", api_test),
    path("api/players/", create_player),
    path("api/players/<int:player_id>/", player_detail),
    path("api/recipes/", include("recipes.urls")),
]
