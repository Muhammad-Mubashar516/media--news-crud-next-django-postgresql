from rest_framework import serializers
from .models import Profile
    
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
        # ImageField hone ki wajah se Django khud samajh jayega ke File handle karni hai