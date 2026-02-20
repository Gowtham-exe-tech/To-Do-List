from django.urls import path
from .views import *

urlpatterns = [
   path('tasks/',task_list,name="task_list"),
   path("complete/<int:task_id>/",complete_task, name="complete_task"),
   path("delete/<int:task_id>/",delete_task,name="delete_task"),

]