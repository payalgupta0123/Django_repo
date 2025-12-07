from django.shortcuts import render,redirect
from base.models import TaskModel,History
# Create your views here.
def home(request):
    data=TaskModel.objects.all()
    return render(request, 'home.html', {'data':data})

def add(request):
    # request.POST['title']---> multivalue error comes beacuse here after the submiting data is stored and we are directly trying to put the data 
    if request.method == 'POST':
        title_data=request.POST['title']
        desc_data=request.POST['desc']
        print(title_data, desc_data)
        TaskModel.objects.create(
            title=title_data,
            desc=desc_data
        )
        return redirect('home')
    return render(request, 'add.html')

def update(request,pk):
    #old data
    task=TaskModel.objects.get(id=pk)

    #new data
    if request.method == 'POST':
        title_data=request.POST['title']
        desc_data=request.POST['desc']
        print(title_data, desc_data)

        task.title=title_data
        task.desc=desc_data
        task.save()

        return redirect('home')
    return render(request, 'update.html', {'data':task})

def confirm_delete(request,pk):
    old_data=TaskModel.objects.get(id=pk)
    return render(request, 'delete_.html', {'data': old_data})

def delete_(request,pk):
    old_data=TaskModel.objects.get(id=pk)
    History.objects.create(title=old_data.title, desc=old_data.desc)
    old_data.delete()
    return redirect('home')
def trash(request):
    all_data=History.objects.all()
    return render(request, 'trash.html', {'data':all_data})

def clear_all(request):
    all_data=History.objects.all()
    all_data.delete()
    return redirect('trash')

def restore_all(request):
    all_data=History.objects.all()
    for task in all_data:
        TaskModel.objects.create(title=task.title, desc=task.desc)
    all_data.delete()
    return redirect('trash')
