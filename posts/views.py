from django.http import HttpResponse
from django.views.generic import TemplateView

# def index(request):
#     return HttpResponse("Hello, world. You're at the polls index.")

class index(TemplateView):
    template_name='index.html'

class education(TemplateView):
    template_name='education.html'
    
class contact(TemplateView):
    template_name ='contact.html'

class about(TemplateView):
    template_name = 'about.html'

class college(TemplateView):
    template_name = 'college.html'

class blog(TemplateView):
    template_name = 'blog.html'