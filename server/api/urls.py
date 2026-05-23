from django.urls import path
from .views import CertificationListView, ContactCreateView, ProjectDetailView, ProjectListView, SkillListView

urlpatterns = [
    path('projects/', ProjectListView.as_view(), name='projects-list'),
    path('projects/<slug:slug>/', ProjectDetailView.as_view(), name='project-detail'),
    path('skills/', SkillListView.as_view(), name='skills-list'),
    path('certifications/', CertificationListView.as_view(), name='certifications-list'),
    path('contact/', ContactCreateView.as_view(), name='contact-create'),
]
