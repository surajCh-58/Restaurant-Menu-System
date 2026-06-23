from django.urls import path
from . import views

urlpatterns = [
    path("insert",views.InsertEdit,name="insert"),
    path("edit/<int:pk>",views.InsertEdit,name="edititem"),
    path("delete/<int:pk>",views.DeleteItem,name="deleteitem"),
    path("allitems",views.AllItems,name="allitems")
]
