from rest_framework import serializers
from .models import Portail

class PortailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Portail
        fields = '__all__'