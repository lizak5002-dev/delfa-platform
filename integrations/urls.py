from django.urls import path
from .views import SyncFrom1CView

urlpatterns = [
    path("sync/1c/", SyncFrom1CView.as_view(), name="sync_from_1c"),
]