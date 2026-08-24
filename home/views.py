from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project
from .forms import ContactForm


def home(request):

    projects = Project.objects.all()

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent successfully!")
            return redirect('home')

    else:
        form = ContactForm()

    return render(request, 'home/home.html', {
        'projects': projects,
        'form': form
    })