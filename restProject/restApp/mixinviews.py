from restApp.models import Snippet
from restApp.serializers import SnippetSerializer
from rest_framework import generics
from rest_framework import mixins

# A mixin extends the functionality of a class without using inheritance. 
# It allows you to add specific behavior to a class by including the mixin as a component, rather than creating a new subclass. 
# This promotes code reuse and separation of concerns.

# ============ LIST AND CREATE VIEW ============
# Handles GET (list all snippets) and POST (create new snippet)
class SnippetList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
   #class attributes that specify the queryset and serializer to use for this view
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer
   
   #class methods that handle HTTP GET and POST requests by delegating to the appropriate mixin methods
   def get(self, request, *args, **kwargs):
      return self.list(request, *args, **kwargs)

   def post(self, request, *args, **kwargs):
      return self.create(request, *args, **kwargs)


# ============ RETRIEVE VIEW ============
# RetrieveModelMixin: Handles HTTP GET for a single object by primary key
# Provides the retrieve() method which fetches a single object
class SnippetRetrieve(mixins.RetrieveModelMixin, generics.GenericAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer
   
   def get(self, request, *args, **kwargs):
      # retrieve() method provided by RetrieveModelMixin
      return self.retrieve(request, *args, **kwargs)


# ============ UPDATE VIEW ============
# UpdateModelMixin: Handles HTTP PUT (full update) and PATCH (partial update) for a single object
# Provides update() and partial_update() methods
class SnippetUpdate(mixins.UpdateModelMixin, generics.GenericAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer
   
   def put(self, request, *args, **kwargs):
      # update() method provided by UpdateModelMixin (replaces entire object)
      return self.update(request, *args, **kwargs)
   
   def patch(self, request, *args, **kwargs):
      # partial_update() method provided by UpdateModelMixin (partial update)
      return self.partial_update(request, *args, **kwargs)


# ============ DESTROY VIEW ============
# DestroyModelMixin: Handles HTTP DELETE for a single object
# Provides the destroy() method which deletes a single object
class SnippetDestroy(mixins.DestroyModelMixin, generics.GenericAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer
   
   def delete(self, request, *args, **kwargs):
      # destroy() method provided by DestroyModelMixin
      return self.destroy(request, *args, **kwargs)


# ============ COMBINED DETAIL VIEW ============
# Combines multiple mixins to handle ALL operations on a single object (GET, PUT, PATCH, DELETE)
class SnippetDetail(mixins.RetrieveModelMixin,
                    mixins.ListModelMixin,
                    mixins.UpdateModelMixin,
                    mixins.DestroyModelMixin, 
                    generics.GenericAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer
   
   def get(self, request, *args, **kwargs):
      return self.retrieve(request, *args, **kwargs)
   
   def put(self, request, *args, **kwargs):
      return self.update(request, *args, **kwargs)
   
   def patch(self, request, *args, **kwargs):
      return self.partial_update(request, *args, **kwargs)
   
   def delete(self, request, *args, **kwargs):
      return self.destroy(request, *args, **kwargs)


# ============ CONCRETE GENERIC VIEWS (Alternative approach) ============
# These are pre-built views that combine GenericAPIView + mixins automatically
# No need to define HTTP methods—they handle it internally

# Equivalent to SnippetList above
class SnippetListConcrete(generics.ListCreateAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer


# Equivalent to SnippetDetail above (handles GET, PUT, PATCH, DELETE)
class SnippetDetailConcrete(generics.RetrieveUpdateDestroyAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer


# Single retrieve only
class SnippetRetrieveConcrete(generics.RetrieveAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer


# Single create only
class SnippetCreateConcrete(generics.CreateAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer


# Single update only
class SnippetUpdateConcrete(generics.UpdateAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer


# Single delete only
class SnippetDestroyConcrete(generics.DestroyAPIView):
   queryset = Snippet.objects.all()
   serializer_class = SnippetSerializer