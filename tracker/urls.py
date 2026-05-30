from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('', views.landing, name='landing'),
    path('subscription/<int:pk>/', views.subscription_detail, name='subscription_detail'),
    path('about/', views.about, name='about'),

    # Auth
    path('admin-panel/login/', views.admin_login, name='admin_login'),
    path('admin-panel/logout/', views.admin_logout, name='admin_logout'),

    # Dashboard
    path('admin-panel/', views.dashboard, name='dashboard'),

    # Subscription CRUD
    path('admin-panel/subscriptions/', views.sub_list, name='sub_list'),
    path('admin-panel/subscriptions/tambah/', views.sub_create, name='sub_create'),
    path('admin-panel/subscriptions/<int:pk>/edit/', views.sub_edit, name='sub_edit'),
    path('admin-panel/subscriptions/<int:pk>/hapus/', views.sub_delete, name='sub_delete'),

    # Category CRUD
    path('admin-panel/kategori/', views.cat_list, name='cat_list'),
    path('admin-panel/kategori/tambah/', views.cat_create, name='cat_create'),
    path('admin-panel/kategori/<int:pk>/edit/', views.cat_edit, name='cat_edit'),
    path('admin-panel/kategori/<int:pk>/hapus/', views.cat_delete, name='cat_delete'),

    # Tips CRUD
    path('admin-panel/tips/', views.tip_list, name='tip_list'),
    path('admin-panel/tips/tambah/', views.tip_create, name='tip_create'),
    path('admin-panel/tips/<int:pk>/edit/', views.tip_edit, name='tip_edit'),
    path('admin-panel/tips/<int:pk>/hapus/', views.tip_delete, name='tip_delete'),
]
