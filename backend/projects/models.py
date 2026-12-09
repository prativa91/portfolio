
from django.db import models


class Project(models.Model):

    CATEGORY_CHOICES = [
        ('AI/ML', 'AI/ML'),
        ('Backend', 'Backend'),
        ('Full Stack', 'Full Stack'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField()
    technologies = models.TextField(
        help_text="Enter technologies separated by commas."
    )
    github_url = models.URLField(blank=True)
    live_demo_url = models.URLField(blank=True)
    image = models.URLField(blank=True)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
