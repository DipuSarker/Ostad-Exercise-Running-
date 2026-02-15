# from django.urls import path
# from . import views

# urlpatterns = [
#     # path('', views.student_list, name='sudent_list'),
#     path('', views.StudentList.as_view(), name='sudent_list'),
#     # path('create/', views.student_create, name='sudent_create'),
#     path('create/', views.StudentCreateView.as_view(), name='sudent_create'),
#     # path('update/<int:id>/', views.update_student, name='update_student'),
#     path('update/<int:id>/', views.StudentUpdateView.as_view(), name='update_student'),
    
#     # path('delete/<int:id>/', views.delete_student, name='delete_student'),
#     path('delete/<int:id>/', views.StudentDeleteView.as_view(), name='delete_student'),
# ]

from django.urls import path
from  .views import  *

urlpatterns = [
    path('', student_list)
]