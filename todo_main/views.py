
from todo.models import Task
from django.shortcuts import render
# from django.http import HttpResponse

def home(request):
    tasks = Task.objects.filter(is_complted =False).order_by('-updated_at')
    # print(task)
    context ={
        'tasks' : tasks,
    }
     
    return render(request , 'home.html',context)