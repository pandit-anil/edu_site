from django.db import models
from django.conf import settings


#Chapter wise questions

class Topic(models.Model):
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    
class Part(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='parts')
    name=models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.topic.name}- {self.name}"
    
class MCQ(models.Model):
   part = models.ForeignKey(Part, on_delete=models.CASCADE, related_name='mcqs')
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
       return f"{self.part.name}: {self.question}"
   
