from rest_framework import serializers
from .models import SuiviProgression

class ProgressionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SuiviProgression
        fields = '__all__'