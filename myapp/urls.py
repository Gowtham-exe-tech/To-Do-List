from django.urls import path
from .views import *

urlpatterns = [
   path('tasks/',task_list,name="task_list"),
]