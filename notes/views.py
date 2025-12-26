

# Create your views here.
from django.shortcuts import render, redirect
from .models import Note

def home(request):
    notes = Note.objects.all()
    return render(request, 'notes/home.html', {'notes': notes})

def add_note(request):
    if request.method == 'POST':
        Note.objects.create(
            title=request.POST['title'],
            content=request.POST['content']
        )
        return redirect('/')
    return render(request, 'notes/add.html')

def edit_note(request, id):
    note = Note.objects.get(id=id)
    if request.method == 'POST':
        note.title = request.POST['title']
        note.content = request.POST['content']
        note.save()
        return redirect('/')
    return render(request, 'notes/edit.html', {'note': note})

def delete_note(request, id):
    note = Note.objects.get(id=id)
    note.delete()
    return redirect('/')