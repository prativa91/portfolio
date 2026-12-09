
from rest_framework import serializers
from .models import Project


class ProjectSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project

        fields = [
            'id',
            'title',
            'slug',
            'category',
            'description',
            'technologies',
            'github_url',
            'live_demo_url',
            'image',
            'is_published',
            'created_at',
            'updated_at',
        ]
# - serializers.ModelSerializer: Automatically creates serializer fields based on your Django model.
# - model = Project: Connects the serializer to your Project database model.
# - fields: Specifies which model fields should be included in the API response.