from django.urls import path
from .views import upload_view, result_view, history_view

app_name = "classify"

urlpatterns = [
    path("", upload_view, name="upload"),
    path("result/<int:pk>/", result_view, name="result"),
    path("history/", history_view, name="history"),
]