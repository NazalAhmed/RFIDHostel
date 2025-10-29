from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Student, AttendanceLog
from .serializers import StudentSerializer, AttendanceLogSerializer
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone

class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class AttendanceLogCreateView(generics.CreateAPIView):
    queryset = AttendanceLog.objects.all()
    serializer_class = AttendanceLogSerializer

    def create(self, request, *args, **kwargs):
        uid = request.data.get('rfid_uid')
        status_type = request.data.get('status', 'IN')
        try:
            student = Student.objects.get(rfid_uid=uid)
            AttendanceLog.objects.create(student=student, status=status_type, timestamp=timezone.now())
            return Response({"message": "Access Granted", "student": student.name}, status=status.HTTP_201_CREATED)
        except Student.DoesNotExist:
            return Response({"message": "Access Denied"}, status=status.HTTP_404_NOT_FOUND)