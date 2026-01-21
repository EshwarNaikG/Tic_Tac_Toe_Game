from django.urls import path
from .views import tictactoe

urlpatterns = [
    path("", tictactoe, name="tictactoe"),
]
