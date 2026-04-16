from django.urls import path
from . import views 

urlpatterns = [
    path('', views.main, name='home'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie'),
]