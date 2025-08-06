from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('info/',views.info,name='info'),
    path('info/<int:info_id>/',views.view_info,name='view_info'),
    path('update/<int:info_id>/',views.update_info,name='update_info'),
    path('delet/<int:info_id>/',views.delete_info,name='delete_info'),
    path('search/',views.search,name='search'),
    path('',views.padge_404,name='padge_404'),
]
 

 