from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib import messages
from django.views.decorators.http import require_POST
import logging
from .forms import *
from .models import Info

logger = logging.getLogger(__name__)

def index(request):
    return render(request, 'web/index.html')

def register(request):
    if settings.DEMO_MODE:
        messages.info(request, 'Registration is off in the demo. Use the demo account below.')
        return redirect('login')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            # New accounts cannot log in until an admin approves them.
            user = form.save(commit=False)
            user.is_active = False
            user.save()
            messages.info(request, 'Account created. You can log in after an admin approves it.')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    
    context = {'form': form}
    return render(request, 'web/register.html', context)

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Login is successfully')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password, or the account is waiting for approval.')
    else:
        form = LoginForm()

    return render(request, 'web/login.html', {'form': form})

@login_required(login_url='login')
def dashboard(request):
    info_list = Info.objects.all()
    return render(request, 'web/dashboard.html', {'info': info_list})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')

@login_required(login_url='login')
def info(request):
    if request.method == 'POST':
        form = CreatInfo(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Info added successfully')
            return redirect('dashboard')
    else:
        form = CreatInfo()
    return render(request, 'web/creat-info.html', {'form': form})

@login_required(login_url='login')
def view_info(request, info_id):
    all_info = get_object_or_404(Info, id=info_id)
    return render(request, 'web/info.html', {'info': all_info})

@login_required(login_url='login')
def update_info(request, info_id):
    info_instance = get_object_or_404(Info, id=info_id)
    if request.method == 'POST':
        form = UpdateInfo(request.POST, instance=info_instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Info updated successfully')
            return redirect('dashboard')
    else:
        form = UpdateInfo(instance=info_instance)
    
    return render(request, 'web/update.html', {'form': form, 'info': info_instance})

@login_required(login_url='login')
@require_POST
def delete_info(request, info_id):
    info_to_delete = get_object_or_404(Info, id=info_id)
    info_to_delete.delete()
    messages.success(request, 'Info deleted successfully')
    return redirect('dashboard')

@login_required(login_url='login')
def search(request):
    query = request.GET.get('q')
    results = []

    try:
        if query:
            id_query = None
            try:
                id_query = int(query)
            except ValueError:
                id_query = None
            
            filters = Q(fName__icontains=query)
            if id_query is not None:
                filters |= Q(id=id_query)
            
            results = Info.objects.filter(filters)
    except Exception as e:
        logger.error("Error during search: %s", e)
        results = []

    return render(request, 'web/search.html', {'results': results, 'query': query})





def padge_404(request,exception):
    return render(request,'web/404.html',status=404)