from restApp.models import Snippet
from restApp.modelSerializers import ModelSnippetSerializer, UserSerializer 
from rest_framework import generics, mixins, permissions, status
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes

# This view is to allow for the creation of users in the browsable API ui
@api_view(['POST'])
@permission_classes([AllowAny])
def user_registeration(request):
   """
   create a new user. Accessible without Auth
   """
   username = request.data.get('username')
   password = request.data.get('password')
   
   if not username or not password:
      return Response(
         {'error': 'username and password are required'},
         status=status.HTTP_400_BAD_REQUEST
      )
   
   if User.objects.filter(username=username).exists():
      return Response(
         {'error': 'username already exists'},
         status=status.HTTP_400_BAD_REQUEST
      )

   user = User.objects.create_user(
      username=username,
      password=password
   )

   return Response(
      {'id': user.id, 'username': user.username},
      status=status.HTTP_201_CREATED
   )
# ============ COMBINED DETAIL VIEW ============
# Combines multiple mixins to handle ALL operations on a single object (GET, PUT, PATCH, DELETE)
class SnippetList(mixins.ListModelMixin, generics.GenericAPIView):
   queryset = Snippet.objects.all()
   serializer_class = ModelSnippetSerializer
   permission_classes = [permissions.IsAuthenticatedOrReadOnly]

   def get(self, request, *args, **kwargs):
      return self.list(request, *args, **kwargs)


class SnippetDetail(mixins.RetrieveModelMixin,
                    mixins.ListModelMixin,
                    mixins.UpdateModelMixin,
                    mixins.DestroyModelMixin, 
                    generics.GenericAPIView):
   queryset = Snippet.objects.all()
   serializer_class = ModelSnippetSerializer
   permission_classes = [permissions.IsAuthenticatedOrReadOnly]
   


   def get(self, request, *args, **kwargs):
      return self.retrieve(request, *args, **kwargs)
   
   def put(self, request, *args, **kwargs):
      return self.update(request, *args, **kwargs)
   
   # this helps to associate the user that created the snippet with the snippet instance
   # since the user isint sent as part of the serialized representation, instead a property 
   # of the incoming request, we can override the perform_create() method to modify how the instance save() method works
   def perform_create(self, serializer):
      serializer.save(owner=self.request.user)
   
   def patch(self, request, *args, **kwargs):
      return self.partial_update(request, *args, **kwargs)
   
   def delete(self, request, *args, **kwargs):
      return self.destroy(request, *args, **kwargs)

class UserList(generics.ListAPIView):
   queryset = User.objects.all()
   serializer_class = UserSerializer

class UserDetail(generics.RetrieveAPIView):
   queryset = User.objects.all()
   serializer_class = UserSerializer

