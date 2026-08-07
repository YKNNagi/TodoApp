from django.urls import path
from . import views

urlpatterns = [
    path("",views.index,name="index"),
    path("complete/<int:todo_id>/",views.complete, name="complete"),
    path("create/",views.create,name="create"),
    path("delete/<int:todo_id>",views.delete, name="delete"),
]