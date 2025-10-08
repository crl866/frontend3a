from django.urls import path
from . import views

urlpatterns = [
    path('api/registration', views.register_user, name='register_user'),
    path('api/registration/<int:user_id>', views.user_detail, name='user_detail'),
]


