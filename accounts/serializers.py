from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:   # ✅ ये missing था
        model = User
        fields = [
            'first_name',
            'last_name',
            'middle_name',
            'email',
            'mobile',
            'password'
        ]

    def create(self, validated_data):
        email=validated_data['email']
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError({
                "email": "User already exists with this email"
            })

        user = User.objects.create_user(
            username=validated_data['email'],   # ✅ email = username
            email=validated_data['email'],
            password=validated_data['password'],  # ✅ auto hashed
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            middle_name=validated_data.get('middle_name', ''),
            mobile=validated_data.get('mobile', ''),
        )
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'first_name',
            'last_name',
            'middle_name',
            'email',
            'mobile',
            'docs_used',
            'docs_limit',
            'is_verified',
        ]
        read_only_fields = ['docs_used', 'docs_limit']