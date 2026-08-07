from django.shortcuts import render,redirect
from .models import Todo

def index(request):
    todos = Todo.objects.all()

    context = {
        "todos" : todos,
    }



    return render(request,"index.html",context)

def complete(request, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.is_completed = True
    todo.save()

    return redirect("index")

def create(request):
    title = request.POST["title"]
    priority = request.POST["priority"]

    Todo.objects.create(
        title=title,
        priority=priority,
    )

    return redirect("index")

def delete(request, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.delete()

    return redirect("index")