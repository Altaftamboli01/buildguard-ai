from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate



class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    role = serializers.ChoiceField(
        choices=[
            (User.Role.BUILDING_OWNER, 'Building Owner'),
            (User.Role.INSPECTOR, 'Inspector'),
            (User.Role.CONTRACTOR, 'Contractor'),
        ]
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'password',
            'role',
        ]

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def create(self, validated_data):
        password = validated_data.pop('password')

        if validated_data['role'] == User.Role.BUILDING_OWNER:
            validated_data['approval_status'] = (
                User.ApprovalStatus.APPROVED
            )
        else:
            validated_data['approval_status'] = (
                User.ApprovalStatus.PENDING
            )

        user = User(**validated_data)
        user.set_password(password)
        user.save()

        return user


    
class LoginSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                "Invalid email or password."
            )

        user = authenticate(
            username=user.username,
            password=password
        )

        if not user:
            raise serializers.ValidationError(
                "Invalid email or password."
            )

        if not user.is_active:
            raise serializers.ValidationError(
                "Your account is inactive."
            )

        if user.approval_status != User.ApprovalStatus.APPROVED:
            raise serializers.ValidationError(
                "Your account is awaiting approval."
            )

        data['user'] = user
        return data



    from django.contrib.auth import authenticate
from rest_framework import serializers
from .models import User


class LoginSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                "Invalid email or password."
            )

        user = authenticate(
            username=user.username,
            password=password
        )

        if not user:
            raise serializers.ValidationError(
                "Invalid email or password."
            )

        if not user.is_active:
            raise serializers.ValidationError(
                "Your account is inactive."
            )

        if user.approval_status != User.ApprovalStatus.APPROVED:
            raise serializers.ValidationError(
                "Your account is awaiting approval."
            )

        data['user'] = user
        return data



class UserProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'role',
            'approval_status',
        ]

        read_only_fields = [
            'id',
            'username',
            'email',
            'role',
            'approval_status',
        ]
