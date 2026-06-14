from rest_framework import serializers
from .models import User,Invoice,Course,Profile,CourseProgres,Section,Rating_and_Review,Tag,SubSection

class UserSerializer(serializers.ModelSerialzer):
    class Meta:
        fields = __all__
        model = User
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        fields = __all__
        model = Invoice

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        fields = __all__
        model = Course

class ProfileSerializers(serializers.ModelSerializer):
    class Meta:
        fields = __all__
        model = Profile

class CourseProgres(serializers.ModelSerializer):
    class Meta:
        fields = __all__
        model = CourseProgres

class SectionSerializer(serializers.ModeSerializer):
    class Meta:
        fields = __all__
        model = Section

class SubSectionSerializer(serializers.ModelSerializer):
    class Meta:
        fields = __all__
        model = SubSection

class Rating_and_ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        fields = __all__
        model = Rating_and_Review

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        fields  = __all__
        models = Tag

