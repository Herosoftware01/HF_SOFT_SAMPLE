

from django.contrib import admin
from django.urls import path,include
from .import views

urlpatterns = [
    path('', views.home, name='home'),
    path('allocate/<str:unitname>/', views.allocate_unit, name='allocate'),
    path('approve-bundle/', views.approve_bundle, name='approve_bundle'),
    path('create_unit_user/', views.create_unit_user, name='create_unit_user'),
    path("unit_login_api/", views.unit_login_api, name="unit_login_api"),
    path("dyeing/", views.dyeing, name="dyeing"),
    path("dyeing_data/", views.dyeing_data, name="dyeing_data"),
    path("dyeing_order_panda/", views.dyeing_order_panda, name="dyeing_order_panda"),
    path("calendar/", views.calendar, name="calendar"),
    path("job-form/", views.job_form_view, name="job_form"),

    path("jobs/", views.job_list, name="job_list"),
    path("jobs/delete/<int:id>/", views.job_delete, name="job_delete"),

    ##################### accounts Advance Email ############
    path('advance_request/', views.advance_request, name='advance_request'),
    path('advance/<int:pk>/confirm/', views.confirm_advance, name='confirm_advance'),
    path('advance/<int:pk>/reject/', views.reject_advance, name='reject_advance'),
    # path('check_mail/', views.check_mail, name='check_mail'),



    ################## HR Resignation Email ##################
    path("employee_resign/", views.employee_resign, name="employee_resign"),



    #############################
    path("m_dash/", views.m_dash, name="m_dash"),
    path("transfer/", views.transfer, name="transfer"),
    path("service/", views.service, name="service"),
    
]
