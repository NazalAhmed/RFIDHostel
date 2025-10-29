from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    rfid_uid = models.CharField(max_length=50, unique=True)
    room_number = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.name} ({self.room_number})"

class AttendanceLog(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=[('IN', 'IN'), ('OUT', 'OUT')])

    def __str__(self):
        return f"{self.student.name} - {self.status} at {self.timestamp}"