from django.urls import path
from . import views

urlpatterns = [

    path("", views.asset_list, name="asset_list"),
    path("request/", views.asset_request, name="asset_request"),
    path("approve/<int:id>/",views.approve_asset,name="approve_asset",),
    path("reject/<int:id>/",views.reject_asset,name="reject_asset",),
]