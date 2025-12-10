from django.urls import path 
from . import views
urlpatterns=[
    path('regist',views.signup_view,name='signup'),
    path('login',views.login_view,name='login'),
    path('home',views.home_view,name='home'),
    path('submit',views.submit_project,name='submit_project'),
    path('submit_list',views.submission_list,name='submission_list'),
    path('submission/<int:pk>/', views.submission_detail, name='submission_detail'),
    path('submission/<int:pk>/edit/', views.edit_submission, name='edit_submission'),
    path('submission/<int:pk>/delete/', views.delete_submission, name='delete_submission'),
    path('full-robot',views.full_robot,name='full-robot'),
    path('succses',views.succesful,name='succses')


]