from django.urls import path
from . import views

urlpatterns = [
    # Landing + Auth
    path('', views.landing_page, name='landing'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),

    # Assignments
    path('assignment/', views.AssignmentListView.as_view(), name='assignment_list'),
    path('assignment/<int:pk>/', views.AssignmentDetailView.as_view(), name='assignment_detail'),
    path('assignment/add/', views.AssignmentCreateView.as_view(), name='assignment_add'),
    path('assignment/<int:pk>/edit/', views.AssignmentUpdateView.as_view(), name='assignment_edit'),
    path('assignment/<int:pk>/delete/', views.AssignmentDeleteView.as_view(), name='assignment_delete'),
]
