from django.urls import path
from .import views

app_name = 'attendance'

urlpatterns = [
    path('attendance/', views.attendance, name='attendance'),
    path('oneday/', views.oneday, name='oneday'),
    path('absent_details/', views.abs_details, name='absent_details'),
    path("monthly_attendance/", views.mothly_attendance, name="monthly_attendance"),
    path('present_details/', views.present_details, name='present_details'),
    path('report/', views.report, name='report'),
    path('bill_page/', views.bill_page, name='bill_page'),
    path('bill/', views.bill, name='bill'),
    path('bill-details/', views.bill_details, name='bill_details'),
    path('pay_dashboard/', views.pay_dashboard, name='pay_dashboard'),
    path('pay_details/', views.pay_bill_details, name='pay_details'),
    path('passing/', views.pass_view, name='passing'),
    path('passing_api/', views.pass_data_api, name='passing_api'),
    path('approval/', views.approval, name='approval'),
    path('api/approval-data/', views.approval_api, name='approval_api'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('resign_report/',views.resign_report,name='resign_report'),
    path('join/',views.join_data,name='join'),
    path('staff/',views.staff_report,name='staff'),
    path('staff_overview/', views.staff_overview, name='staff_overview'),
    path('staff_pre/', views.staff_pre, name='staff_pre'),
    path('staff_abe/', views.staff_abe, name='staff_abe'),
    path("workforce-trends/",views.workforce_trends, name="workforce_trends"),
    path("workforce_unit_trends/",views.workforce_unit_trends, name="workforce_unit_trends"),
    path('', views.home1, name='home'),
    path('home2/', views.home2, name='home2'),


]
