from django.db import models

CATEGORY_OPTIONS = [
    ('Database', 'Database'),
    ('IAC and Automation', 'IAC and Automation'),
    ('Monitoring & Logging', 'Monitoring & Logging'),
    ('Networking', 'Networking'),
    ('Security & IAM', 'Security & IAM'),
    ('Web Hosting', 'Web Hosting'),
    ('Cloud Architecture', 'Cloud Architecture'),
]

class Project(models.Model):
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True)
    category = models.CharField(max_length=64, choices=CATEGORY_OPTIONS)
    summary = models.TextField()
    description = models.TextField()
    architecture_overview = models.TextField(blank=True)
    github_link = models.URLField()
    live_link = models.URLField(blank=True)
    aws_services = models.JSONField(default=list, blank=True)
    screenshots = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

class Skill(models.Model):
    title = models.CharField(max_length=120)
    category = models.CharField(max_length=80)
    level = models.CharField(max_length=60)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title

class Certification(models.Model):
    title = models.CharField(max_length=180)
    provider = models.CharField(max_length=120)
    issued_date = models.CharField(max_length=60)
    details = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} - {self.provider}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Contact from {self.name}"
