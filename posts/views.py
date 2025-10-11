from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import TemplateView
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .models import Notes, Note_Topic, Contact

def Home_page(request):
    topics = Note_Topic.objects.order_by('-id')[:4]
    return render(request, 'index.html', {'topics':topics})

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
  
#Contact View
def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        if not name or not email or not phone or not message:
            messages.error(request, "All fields are required. Please fill out every field.")
            return render(request, 'contact.html', {
                'name': name,
                'email': email,
                'phone': phone,
                'message': message,
            })
        #save into database
        Contact.objects.create(name=name, email=email, phone=phone, message=message)

        #Email Body
        subject = f"New Contact Message From {name}"
        message_body = f"""
        Name:{name}
        Email:{email}
        Phone:{phone}
        Message:{message}
        """
        #Send Mail
        send_mail(
            subject,
            message_body,
            settings.DEFAULT_FROM_EMAIL,
            ['django.anilpandit@gmail.com'],
            fail_silently=False,
        )

        messages.success(request, "Thank you for contacting us! we'll get back to you soon.")
        return redirect('contact')
    return render(request, 'contact.html')


class about(TemplateView):
    template_name ='about.html'

