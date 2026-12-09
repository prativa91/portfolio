
from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'is_published',
        'created_at',
    )

    list_filter = (
        'category',
        'is_published',
    )

    search_fields = (
        'title',
        'description',
        'technologies',
    )

    prepopulated_fields = {
        'slug': ('title',)
    }
# Code	Purpose
# @admin.register(Project)	Registers Project in Django Admin
# list_display	Displays selected columns
# list_filter	Filters projects by category and publication status
# search_fields	Searches project records
# prepopulated_fields	Automatically generates a slug from the title