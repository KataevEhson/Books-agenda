from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView, RetrieveUpdateAPIView, ListCreateAPIView
from rest_framework.viewsets import ModelViewSet
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, IsAuthenticated





class CategoryViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdminUser]

    queryset = Category.objects.all()
    serializer_class = CategorySerializer




class BookGenerics(CreateAPIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    queryset = Book.objects.all()
    serializer_class = BookSerializer




class BookDetailGenerics(RetrieveUpdateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer





class RequestApiView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        ooo = Request.objects.filter(book__user=request.user, status='pending')
        serializer = RequestSerializer(ooo, many=True)
        return Response(serializer.data)

    def post(self, request):
        user = request.data.get('user')
        book = request.data.get('book')
        description = request.data.get('description')

        Request.objects.create(user_id=user, book_id=book, description=description)
        return Response({'message': 'Создано'})





class RequestAcceptView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        req = Request.objects.get(id=pk)

        req.book.user = req.user
        req.book.save()

        req.status = 'accepted'
        req.save()

        return Response({'message': 'Все тебя обманули у тя книгу украли'})