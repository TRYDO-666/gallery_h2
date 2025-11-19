from django.shortcuts import render

def gallery_view(request):
    return render(request, 'gallery.html')


def contact_view(request):
    return render(request, 'contact.html')