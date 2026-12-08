from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
     path('',views.index),
     path('open_signup/',views.open_signup,name="open_signup"),
     path('signup/',views.signup,name='signup'),
     path('open_signin/',views.open_signin,name="open_signin"),
     path('signin/',views.signin,name='signin'),
     path('signout', views.signout, name='signout'),

     #admin urls
     path('admin_home', views.admin_home, name='admin_home'),
     path('open_add_job', views.open_add_job, name='open_add_job'),
     path('add_job', views.add_job, name='add_job'),
     path('show_job', views.show_job, name='show_job'),
     path('open_update_job/<int:job_id>', views.open_update_job, name='open_update_job'),
     path('update_job/<int:job_id>', views.update_job, name='update_job'),
     path('delete_job/<int:job_id>', views.delete_job, name='delete_job'),
     path('manage_jobs/', views.manage_jobs, name='manage_jobs'),
     # ADMIN JOB DETAILS PAGE
     path(
     'admin_job_details/<int:job_id>/',
     views.admin_job_details,
     name='admin_job_details'
     ),

     # JOBSEEKER JOB DETAILS PAGE
     path(
     'jobseeker_job_details/<int:job_id>/',
     views.jobseeker_job_details,
     name='jobseeker_job_details'
     ),
     path('jobseeker_home/',
          views.jobseeker_home, name='jobseeker_home'),

     path('apply_job/<int:job_id>/',
          views.apply_job, name='apply_job'),

     path('my_applications/',
          views.my_applications, name='my_applications'),

     path('saved_jobs/', views.saved_jobs, name='saved_jobs'),

     path('save_job/<int:job_id>/', views.save_job, name='save_job'),

     path('remove_saved_job/<int:saved_id>/', views.remove_saved_job, name='remove_saved_job'),

     # Applicant management
     path('applicants/<int:job_id>/',
          views.applicants, name='applicants'),

     path('update_application_status/<int:application_id>/',
          views.update_application_status,
          name='update_application_status'),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
    
