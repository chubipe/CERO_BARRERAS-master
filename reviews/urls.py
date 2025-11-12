from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.lista_avisos, name='lista_avisos'),
    path('crear_aviso/', views.crear_aviso, name='crear_aviso'),
]