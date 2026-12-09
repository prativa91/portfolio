
from rest_framework import generics
from .models import Project
from .serializers import ProjectSerializer


class ProjectListView(generics.ListAPIView):
    """
    Returns all published portfolio projects.
    """
    serializer_class = ProjectSerializer

    def get_queryset(self):
        return Project.objects.filter(is_published=True)


class ProjectDetailView(generics.RetrieveAPIView):
    """
    Returns details of one published project.
    """
    serializer_class = ProjectSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        return Project.objects.filter(is_published=True)
# We have two API views.

# 1. ProjectListView
# - Retrieves all published projects.
# - Excludes draft projects.
# - Returns project information as JSON.
# 2. ProjectDetailView
# - Retrieves one project using its slug.
# - Only returns published projects.
# - Example: sentiment-checker
#...............................................
# Important Django concepts
# Concept	Meaning
# ListAPIView	Displays a list of database records
# RetrieveAPIView	Retrieves one database record
# get_queryset()	Defines which records can be retrieved
# filter()	Filters database records
# lookup_field	Specifies the field used to identify a record
#......................................
# Next, we'll configure API URLs:
# - /api/projects/
# - /api/projects/sentiment-checker/
# These will be the endpoints React uses to display your portfolio projects.