from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken


@api_view(['POST'])
def create_accoun_api_vievs(request):
    username = request.data.get('username')
    password = request.data.get('password')
    password2 = request.data.get('password2')

    if not username or not password or password != password2:
        return Response({'message':'Заполни все и вровер свой json'})

    user = User.objects.filter(username=username).exists()

    if user:
        return Response({'message':'Такой ник уже ест'})

    User.objects.create_user(username=username, password=password)

    return Response({'message':'Аккаунт создан succes'})






class LoginAPIview(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({'message':'Введи ник и пароль'})

        user = authenticate(request, username=username, password=password)

        if user is not None:
            refresh = RefreshToken.for_user(user=user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            })
        return Response({'message':'Такой юзер уже сецествует'})





