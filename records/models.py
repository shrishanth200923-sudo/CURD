from django.db import models

class StudentInfo(models.Model):
    full_name = models.CharField(max_length=100)
    register_no = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    course = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return f"{self.register_no} - {self.full_name}"