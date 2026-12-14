
from .models import User
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny

from .serializers import RegisterSerializer


from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny

from .serializers import RegisterSerializer, LoginSerializer
from .models import User
from rest_framework.permissions import IsAuthenticated



from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserProfileSerializer


from rest_framework.views import APIView
from rest_framework.response import Response
from .permissions import IsInspector


class RegisterAPIView(generics.CreateAPIView):

    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.save()

        response_data = {
            "message": "Registration successful.",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
                "approval_status": user.approval_status,
            }
        }

        if user.approval_status == User.ApprovalStatus.APPROVED:
            token, created = Token.objects.get_or_create(user=user)
            response_data["token"] = token.key
        else:
            Token.objects.filter(user=user).delete()
            response_data["message"] = (
                "Registration successful. Your account is awaiting admin approval."
            )

        return Response(
            response_data,
            status=status.HTTP_201_CREATED
        )

class LoginAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():

            user = serializer.validated_data['user']

            token, created = Token.objects.get_or_create(
                user=user
            )

            return Response(
                {
                    "message": "Login successful.",
                    "token": token.key,
                    "user": {
                        "id": user.id,
                        "username": user.username,
                        "email": user.email,
                        "role": user.role,
                        "approval_status": user.approval_status,
                    }
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    
class LogoutAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        # Delete the authenticated user's token
        request.auth.delete()

        return Response(
            {
                "message": "Logout successful."
            },
            status=status.HTTP_200_OK
        )

class UserProfileAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = UserProfileSerializer(request.user)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    def patch(self, request):

        serializer = UserProfileSerializer(
            request.user,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {
                "message": "Profile updated successfully.",
                "user": serializer.data
            },
            status=status.HTTP_200_OK
        )

class InspectorTestAPIView(APIView):

    permission_classes = [IsInspector]

    def get(self, request):
        return Response({
            "message": "Inspector access granted!",
            "role": request.user.role,
            "username": request.user.username
        })
