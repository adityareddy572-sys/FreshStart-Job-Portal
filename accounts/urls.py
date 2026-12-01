from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name="register"),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('applications/', views.applications, name='applications'),
    path('remove-resume/',views.remove_resume, name='remove_resume'),

    path(
        'cacel-application/<int:application_id>/',
        views.cancel_application,
        name='cancel_application'
    ),
]