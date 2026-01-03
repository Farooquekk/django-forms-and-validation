from django.shortcuts import render,redirect
from .forms import ContactForm,FeedbackForm

# Create your views here.
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            return redirect('contact')
        
    else:
        form = ContactForm()
    return render(request,'feedback/contact.html',{'form':form}) 


def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('feedback')
    else:
        form = FeedbackForm()
    return render(request,'feedback/feedback.html',{'form':form})
    
