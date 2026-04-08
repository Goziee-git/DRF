# a class based view pattern allowing for the reusability of code and the use of mixins to add common behavior to our views

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from restApp.modelSerializers import ModelSnippetSerializer
from restApp.models import Snippet
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

@method_decorator(csrf_exempt, name='dispatch')
class SnippetList(APIView):
    """
    List all snippets or create a new snippet
    """
    def get(self, request, format=None):
        snippets = Snippet.objects.all()
        serializer = ModelSnippetSerializer(snippets, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        #instance of the serializer class with the POST data binded to the request
        serializer = ModelSnippetSerializer(data=request.data)
        #validate the data and save if valid
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# view to retrieve, update or delete a snippet instance
@method_decorator(csrf_exempt, name='dispatch')
class SnippetDetail(APIView):
    """
    Retrieve, update or delete a snippet instance
    """

    # get a code snippet using its pk
    def get_object(self, pk):
        try:
            return Snippet.objects.get(pk=pk)
        except Snippet.DoesNotExist:
            raise Http404

    # get request for a snippet
    def get(self, request, pk, format=None):
        snippet = self.get_object(pk)
        serializer = ModelSnippetSerializer(snippet)
        return Response(serializer.data)

    # update a snippet instance (PUT request)
    def put(self, request, pk, format=None):
        snippet = self.get_object(pk)
        serializer = ModelSnippetSerializer(snippet, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    # delete a snippet instance
    def delete(self, request, pk, format=None):
        snippet = self.get_object(pk)
        snippet.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
