from django.db import models


class Note_Topic(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='notes/Topic_images/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.BooleanField(default=True)
    def __str__(self):
        return self.title


class Notes(models.Model):
    topic_name = models.ForeignKey(Note_Topic, on_delete=models.CASCADE, related_name='Note_Topic')
    title= models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    category=models.CharField(max_length=255)
    pdf_file= models.FileField(upload_to='notes/pdfs/', blank=True, null=True)
    image = models.ImageField(upload_to='notes/images/', blank=True, null=True)
    link = models.URLField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    


