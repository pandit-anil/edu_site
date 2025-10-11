from django.db import models
from django.conf import settings

class Exam(models.Model):
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Exam_Part(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='examparts')
    name=models.CharField(max_length=300)
    year=models.CharField(max_length=4)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.exam.name}- {self.name}"
    
class Exam_MCQ(models.Model):
   exampart = models.ForeignKey(Exam_Part, on_delete=models.CASCADE, related_name='exammcqs')
   question = models.TextField()
   option_a = models.CharField (max_length=255) 
   option_b = models.CharField (max_length=255) 
   option_c = models.CharField (max_length=255) 
   option_d = models.CharField (max_length=255) 
   correct_answer = models.CharField(max_length=1, choices=[
       ('A', 'Option A'),
       ('B', 'Option B'),
       ('C', 'Option C'),
       ('D', 'Option D'),
   ])
   explanation = models.TextField(blank=True, null=True)
   created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
   is_approved = models.BooleanField(default=False) 

   def __str__(self):
       return f"{self.exampart.name}: {self.question}"
