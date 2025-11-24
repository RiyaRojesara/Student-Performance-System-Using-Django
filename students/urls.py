from django.urls import path
from . import views

app_name = "students"

urlpatterns = [
    path("",views.HomePage),
    path("about/",views.AboutPage),
    path("contact/",views.ContactPage),
    path('students/', views.student_list, name='student_list'),
    path('top-students/', views.top_students, name='top_students'),
    path('failed/', views.failed_students, name='failed_students'),
    path('starts-with-r/', views.starts_with_r, name='starts_with_r'),
    path('ordered/', views.ordered_students, name='ordered_students'),
    path('summary/', views.summary, name='summary'),
    path("", views.student_list, name="list"),
    path("add-student/", views.add_student, name="add_student"),
    path('', views.student_list, name='list'),
    path('add/', views.add_student, name='add'),
    path('edit/<int:id>/', views.edit_student, name='edit'),
    path('delete/<int:id>/', views.delete_student, name='delete'),
    path("dashboard/", views.dashboard, name="dashboard"),
]

