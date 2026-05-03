from rest_framework import serializers
from .models import CoursCollectif, Reservation

class CoursCollectifSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoursCollectif
        fields = '__all__'

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'