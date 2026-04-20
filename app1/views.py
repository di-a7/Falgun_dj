from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Todolist
# Create your views here.
# from project.settings import ....
def home(request):
   people = [
      {
         "name": "Alice Johnson", "age": 8,"contact": "alice.j@email.com"
      },
      {
         "name": "Marcus Chen", "age": 34, "contact": "555-012-3456"
      },
      {
         "name": "Sarah Miller", "age": 60, "contact": "smiller_dev@webmail.org"
      },
      {
         "name": "David Smith", "age": 45, "contact": "d.smith78@provider.net"
      },
      {
         "name": "Diya", "age": 45, "contact": "d.siya@provider.net"
      },
   ]
   context = {
      "people": people,
      "heading":"User detail",
      "title":"HomePage"
   }
   return render(request,'home.html', context)

def index(request):
   return render(request,'index.html')

# about_us: create a html page
# name, position, 

# contact: create a html page
# name, contact_info


def tasks(request):
   tasks = Todolist.objects
   todo = tasks.all()            # select * from app1_todolist;
   total = todo.count()
   completed = tasks.filter(status = True).count()
   pending = tasks.filter(status = False).count()
   context = {
      "tasks": todo,
      "total":total,
      "completed":completed,
      "pending":pending
   }
   return render(request,'tasks.html', context)

def create(request):
   if request.method == "POST":
      title = request.POST.get('title')
      description = request.POST.get('description')
      if title == '' or description == '':
         context = {
            'error':"Both fields are required."
         }
         # raise Exception("hello")
         return render(request,'create.html', context)
      Todolist.objects.create(name = title, description = description)
      return redirect('/tasks/')
   return render(request,'create.html')

# { "title":"first task", "description":"task description" }

def mark(request, id):
   task = Todolist.objects.get(id = id)
   task.status = True
   task.save()
   return redirect('/tasks/')

def task_update(request,id):
   task = Todolist.objects.get(id = id)
   if request.method == "POST":
      title = request.POST.get('title')
      description = request.POST.get('description')
      if title == '' or description == '':
         context = {
            'error':"Both fields are required."
         }
         return render(request,'edit.html', context)
      task.name = title
      task.description = description
      task.save()
      return redirect('/tasks/')
   context = {"tasks":task}
   return render(request,'edit.html', context)


def delete(request,id):
   task = Todolist.objects.get(id = id)
   task.delete()
   return redirect('/tasks/')

# delete function: 
# add delete button in task.html page, 
# url, 
# get queryset using id, 
# delete, 
# redirect to /tasks/ page