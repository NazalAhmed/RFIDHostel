from django.urls import path
from .views import StudentListCreateView, AttendanceLogCreateView

urlpatterns = [
    path('students/', StudentListCreateView.as_view(), name='students'),
    path('attendance/', AttendanceLogCreateView.as_view(), name='attendance'),
]