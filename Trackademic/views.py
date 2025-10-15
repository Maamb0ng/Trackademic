from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Assignment
from .forms import AssignmentForm
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

# --- Landing page ---
def landing_page(request):
    return render(request, 'trackademic/landing.html')

# --- Register view ---
def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password1']
        confirm = request.POST['password2']

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return redirect('register')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        # Log the user in immediately after registration
        login(request, user)
        messages.success(request, "Account created successfully!")
        return redirect('assignment_list')

    return render(request, 'trackademic/register.html')

# --- Login view ---
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('assignment_list')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, 'trackademic/login.html')

# --- Logout view ---
def logout_view(request):
    logout(request)
    return redirect('landing')

# --- Assignment views ---
@method_decorator(login_required, name='dispatch')
class AssignmentListView(ListView):
    model = Assignment
    template_name = 'trackademic/assignment_list.html'
    context_object_name = 'assignments'

@method_decorator(login_required, name='dispatch')
class AssignmentDetailView(DetailView):
    model = Assignment
    template_name = 'trackademic/assignment_detail.html'
    context_object_name = 'assignment'

@method_decorator(login_required, name='dispatch')
class AssignmentCreateView(CreateView):
    model = Assignment
    form_class = AssignmentForm
    template_name = 'trackademic/assignment_form.html'
    success_url = reverse_lazy('assignment_list')

@method_decorator(login_required, name='dispatch')
class AssignmentUpdateView(UpdateView):
    model = Assignment
    form_class = AssignmentForm
    template_name = 'trackademic/assignment_form.html'
    success_url = reverse_lazy('assignment_list')

@method_decorator(login_required, name='dispatch')
class AssignmentDeleteView(DeleteView):
    model = Assignment
    template_name = 'trackademic/assignment_confirm_delete.html'
    success_url = reverse_lazy('assignment_list')
