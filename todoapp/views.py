from django.shortcuts import render,redirect
from django.contrib.auth.views import LoginView,LogoutView
from django.views.generic.edit import FormView
from django.contrib.auth import login
from .form import SignUpForm,TaskForm,ContactForm
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Task,Contact
from django.urls  import reverse_lazy
# Create your views here.
from django.views.generic import UpdateView,CreateView,TemplateView,ListView,DetailView,DeleteView

class HomeView(TemplateView):
    template_name='home.html'

class AboutView(TemplateView):
    template_name='about.html'

class ContactView(TemplateView):
    template_name='contact.html'


class UserLoginView(LoginView):
    template_name='login.html'

class UserLogoutView(LogoutView):
    next_page='login'

class SignUpView(FormView):
    template_name='signup.html'
    form_class=SignUpForm


    def form_valid(self, form):
        user=form.save()
        login(self.request,user)
        return redirect('task-list')


class TaskListView(LoginRequiredMixin,ListView):
    model=Task
    template_name="task_list.html"
    context_object_name='tasks'

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)
    
    
class TaskDetailView(LoginRequiredMixin,DetailView):
    model=Task
    template_name='DetailTask.html'
    context_object_name='detail'

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

class TaskDeleteView(LoginRequiredMixin,DeleteView):
    model=Task
    template_name='delete_list.html'
    context_object_name='delete'
    success_url= reverse_lazy('task-list')  

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)



class TaskCreateView(LoginRequiredMixin,CreateView):
    model=Task
    form_class= TaskForm
    template_name='taskCreate.html'
    success_url=reverse_lazy('task-list')

    def form_valid(self, form):
         form.instance.user=self.request.user
         return super().form_valid(form)
    

class TaskUpdateView(LoginRequiredMixin,UpdateView):
    model=Task
    form_class= TaskForm
    template_name='taskCreate.html'
    success_url=reverse_lazy('task-list')
   
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

    def form_valid(self, form):
         form.instance.user=self.request.user
         return super().form_valid(form)
    
class  ContactviewForm(LoginRequiredMixin,CreateView):
    model=Contact
    form_class=ContactForm
    template_name='contact.html'
    success_url=reverse_lazy('contact-sucess')

    def form_valid(self,form):
         form.instance.user=self.request.user
         return super().form_valid(form)
    

class Contact_Sucess(LoginRequiredMixin,TemplateView):
    template_name='ContactSucess.html'
    