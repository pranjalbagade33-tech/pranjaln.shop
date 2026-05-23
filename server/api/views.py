from django.conf import settings
from django.core.mail import send_mail
from rest_framework import generics
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import Certification, ContactMessage, Project, Skill
from .serializers import CertificationSerializer, ContactMessageSerializer, ProjectSerializer, SkillSerializer


class ProjectListView(generics.ListAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class ProjectDetailView(generics.RetrieveAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    lookup_field = 'slug'


class SkillListView(generics.ListAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer


class CertificationListView(generics.ListAPIView):
    queryset = Certification.objects.all()
    serializer_class = CertificationSerializer


@method_decorator(csrf_exempt, name='dispatch')
class ContactCreateView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        notification_email = getattr(settings, 'CONTACT_NOTIFICATION_EMAIL', None)

        if notification_email:
            try:
                payload = response.data
                subject = f"New contact request from {payload.get('name', 'Unknown')}"
                plain_message = (
                    f"Name: {payload.get('name', '')}\n"
                    f"Email: {payload.get('email', '')}\n"
                    f"Subject: {payload.get('subject', '')}\n\n"
                    f"Message:\n{payload.get('message', '')}\n"
                )
                send_mail(
                    subject,
                    plain_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [notification_email],
                    fail_silently=True,
                )
            except Exception:
                pass

        return Response({'status': 'success', 'message': 'Contact request received.', 'data': response.data})
