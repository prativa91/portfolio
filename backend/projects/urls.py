
from django.urls import path
from .views import ProjectListView, ProjectDetailView

urlpatterns = [
    path('projects/', ProjectListView.as_view(), name='project-list'),
    path('projects/<slug:slug>/', ProjectDetailView.as_view(), name='project-detail'),
]
# - projects/ retrieves the list of published projects.
# - projects/<slug:slug>/ retrieves one project using its slug.
# - as_view() converts the class-based view into a callable Django view.