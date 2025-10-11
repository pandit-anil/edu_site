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
    topic_name = models.ForeignKey(Note_Topic, on_delete=models.CASCADE, related_name='notetopic')
    title= models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    pdf_file= models.FileField(upload_to='notes/pdfs/', blank=True, null=True)
    image = models.ImageField(upload_to='notes/images/', blank=True, null=True)
    link = models.URLField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    

class SystemSetting(models.Model):
    name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='notes/sys_images/', blank=True, null=True)
    slogan = models.CharField(max_length=300)
    email = models.EmailField()
    phone_num = models.CharField(max_length=15)
    address = models.CharField(max_length=255)
    location= models.URLField(max_length=500, blank=True, null=True)
    year = models.CharField(max_length=4,null=True, blank= True)
    description = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.pk and SystemSetting.objects.exists():
            SystemSetting.objects.all().delete()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
    class Meta:
        verbose_name_plural = "System Settings"

  

class Contact(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    