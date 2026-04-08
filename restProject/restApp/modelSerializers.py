from rest_framework import serializers
from restApp.models import Snippet
# add user models
from django.contrib.auth.models import User


class ModelSnippetSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")
    
    class Meta:
        model = Snippet
        fields = ["id", "title", "code", "linenos", "language", "style", "owner"]


class UserSerializer(serializers.ModelSerializer):
    snippets = serializers.PrimaryKeyRelatedField(many=True, queryset=Snippet.objects.all())      

    class Meta:
        model = User
        fields = ["id", "username", "snippets"]