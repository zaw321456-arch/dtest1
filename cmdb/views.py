from django.shortcuts import HttpResponse, render,redirect
from .models import Host
from .forms import HostForm
def index(request):
    host_list = Host.objects.all()
    return render(request, 'main.html', {'host_list': host_list})


def add(request):
    if request.method == 'POST':
        form = HostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = HostForm()
    return render(request, 'add.html', {'form': form})
# Create your views here.
