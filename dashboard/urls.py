from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('customers/', views.customers_view, name='customers'),
    path('recommendations/', views.recommendations_view, name='recommendations'),
    path('graph_analytics/', views.graph_analytics_view, name='graph_analytics'),
]