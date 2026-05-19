from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('set-lang/<str:lang>/', views.set_language, name='set_language'),
    path('book/', views.book_transfer, name='book_transfer'),
]
