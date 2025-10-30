# app/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from .views import PostListView, PostDetailView

urlpatterns = [
    path('postlist/', PostListView.as_view(), name='postlist'),
    path('postdetail/<slug:slug>/', PostDetailView.as_view(), name='postdetail'),

    # optional: built-in auth views (uses templates/app/login.html)
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]
