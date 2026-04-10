
from django.contrib import admin
from django.urls import path
from app import views
urlpatterns = [
    path('',views.index, name="index"),
    path('register',views.register, name="register"),
    path('log_in',views.log_in, name="log_in"),
    path('admin_login',views.admin_login, name="admin_login"),
    path('dashboard',views.dashboard, name="dashboard"),
    path('log_out/', views.log_out, name='log_out.html'),
    path('admin_dashboard',views.admin_dashboard, name="admin_dashboard"),
    path('event/<int:event_id>/', views.show_event, name='show_event'),
    path('buy_ticket/<int:event_id>/', views.buy_ticket, name='buy_ticket'),
    path('delete_event/<int:event_id>/', views.delete_event, name='delete_event'),
    path('update_event/<int:event_id>/', views.update_event, name='update_event'),

    # path('buy_ticket/<int:event_id>/', views.buy_ticket, name='buy_ticket')
    
    
    
    
]
