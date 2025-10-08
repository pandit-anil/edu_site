from django.shortcuts import render, redirect,get_object_or_404
from django.views.generic import TemplateView
from .models import Notes, Note_Topic

class index(TemplateView):
    template_name='index.html'

#Display All notes Categories
def notes_category(request):
    note_topic = Note_Topic.objects.filter(status=True)
    return render(request,'notes/category.html',{'note_topic':note_topic})

#Display Subjects
def subjects(request,id): 
    topic=get_object_or_404(Note_Topic, id=id)
    note =Notes.objects.filter(topic_name=topic)
    return render(request,'notes/display_subject.html',{'topic':topic, 'notes':note})

#Note View
def note_view(request, id):
    sub = get_object_or_404(Notes, id=id)
    return render(request,'notes/view.html',{'sub':sub})

    
    
    
class contact(TemplateView):
    template_name ='contact.html'

class about(TemplateView):
    template_name = 'about.html'

class college(TemplateView):
    template_name = 'college.html'

class blog(TemplateView):
    template_name = 'blog.html'