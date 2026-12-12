# free signals: https://194-242-56-10.sslip.io/m/gh
from django.urls import path

from . import views

urlpatterns = [
    path("", views.guide_list, name="guides"),
    path("<slug:slug>/", views.guide_detail, name="guide"),
]
