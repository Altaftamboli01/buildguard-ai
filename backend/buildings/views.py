
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import BuildingSerializer
from accounts.permissions import IsBuildingOwner


class BuildingCreateAPIView(APIView):

    permission_classes = [IsBuildingOwner]

    def post(self, request):

        serializer = BuildingSerializer(data=request.data)

        if serializer.is_valid():
            building = serializer.save(owner=request.user)

            return Response(
                {
                    "message": "Building registered successfully!",
                    "building": BuildingSerializer(building).data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
