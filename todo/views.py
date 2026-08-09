from django.shortcuts import render,redirect
from .models import Todo
from .forms import TodoForm

def index(request):
    todos = Todo.objects.all()
    form = TodoForm()

    context = {
        "todos" : todos,
        "form" : form,
    }

    return render(request,"index.html",context)

def complete(request, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.is_completed = True
    todo.save()

    return redirect("index")

def create(request):

    form = TodoForm(request.POST)

    if form.is_valid():
        form.save()

        return redirect("index")
    todos = Todo.objects.all()

    context = {
        "todos" : todos,
        "form" : form,
    }

    return render(request,"index.html",context)
        

def delete(request, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.delete()

    return redirect("index")
