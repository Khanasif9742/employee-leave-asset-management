# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.employee_list, name="employee_list"),
#     path("add/", views.employee_add, name="employee_add"),
#     path("edit/<int:id>/", views.employee_edit, name="employee_edit"),
#     path("delete/<int:id>/", views.employee_delete, name="employee_delete"),
#     path("view/<int:id>/", views.employee_detail, name="employee_detail"),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path("", views.employee_list, name="employee_list"),

    path("add/", views.employee_add, name="employee_add"),

    path("edit/<int:id>/", views.employee_edit, name="employee_edit"),

    path("delete/<int:id>/", views.employee_delete, name="employee_delete"),

    path("view/<int:id>/", views.employee_detail, name="employee_detail"),

    path("export/excel/", views.export_excel, name="export_excel"),

    path("export/pdf/", views.export_pdf, name="export_pdf"),
     path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/add/', views.attendance_add, name='attendance_add'),
    path('attendance/edit/<int:id>/', views.attendance_edit, name='attendance_edit'),
    path('attendance/delete/<int:id>/', views.attendance_delete, name='attendance_delete'),
]
