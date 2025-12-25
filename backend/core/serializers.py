from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Makan, Projekto, Kaam

# Transforming the data chikichiki
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class MakanSerializer(serializers.ModelSerializer):
    malik = UserSerializer(read_only=True)
    
    class Meta:
        model = Makan
        fields = '__all__'

class ProjektoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projekto
        fields = '__all__'

class KaamSerializer(serializers.ModelSerializer):
    # Nested serializer for the assigned banda
    banda_details = UserSerializer(source='banda', read_only=True)
    
    class Meta:
        model = Kaam
        fields = '__all__'
