
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('apply/', views.apply_job, name='apply_job'),

    path('save-job/', views.save_job, name='save_job'),

    path('saved-jobs/', views.saved_jobs, name='saved_jobs'),

    path('applications/', views.applications, name='applications'),

    path(
        'remove-saved-job/<int:saved_job_id>/',
        views.remove_saved_job,
        name='remove_saved_job'
    ),
]
