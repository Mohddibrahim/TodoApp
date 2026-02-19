from django.urls import path
from .views import (Contact_Sucess,ContactviewForm,TaskUpdateView,TaskCreateView,UserLoginView,UserLogoutView,SignUpView,HomeView,AboutView,ContactView,TaskListView,TaskDetailView,TaskDeleteView)


urlpatterns = [
    path("",HomeView.as_view(),name="home"),
    path("about/",AboutView.as_view(),name='about'),
    path('contact/',ContactviewForm.as_view(),name='contact'),
    path('login/',UserLoginView.as_view(),name='login'),
    path('logout/',UserLogoutView.as_view(),name='logout'),
    path('signup/',SignUpView.as_view(),name='signup'),
    path('tasks/',TaskListView.as_view(),name='task-list'),
    path('detail-task/<int:pk>/',TaskDetailView.as_view(),name='task-detail'),
    path('delete-list/<int:pk>/',TaskDeleteView.as_view(),name="delete-list"),
    path('Create-list/',TaskCreateView.as_view(),name='task-create'),
    path('update-list/<int:pk>/',TaskUpdateView.as_view(),name='task-update'),
    path('contact-success/',Contact_Sucess.as_view(),name='contact-sucess')
]
