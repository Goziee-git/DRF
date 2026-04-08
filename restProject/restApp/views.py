#from django.shortcuts import render

# Create your views here.
#from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework import status
#from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from restApp.models import Snippet
from restApp.modelSerializers import ModelSnippetSerializer

# REST framework provides wrappers we can use to write API views
# -- @api_view decorator for working with function based views
# -- APIView class for working with class-based views
# REST framework also introduces a `Request` object that extends the regular
# HttpRequest providing more flexible request parsing. request.data handles 'POST', 'PUT', and 'PATCH' methods


#class based view that list all existing snippets or creates a new snippet
# the csrf_exempt decorator here is because we want to POST to this view from a client that wont have a csrf token 
@csrf_exempt
@api_view(['GET', 'POST'])
def snippet_list(request, format=None):
   """
    List all code snippets, or create a new snippet.
   """
   if request.method == "GET":
      snippets = Snippet.objects.all()
      serializer = ModelSnippetSerializer(snippets, many=True)
      #return JsonResponse(serializer.data, safe=False)
      return Response(serializer.data)

   elif request.method == "POST":
      #data = JSONParser().parse(request)
      #serializer = ModelSnippetSerializer(data=data)
      serializer = ModelSnippetSerializer(data=request.data)
      if serializer.is_valid():
         serializer.save()
         #return JsonResponse(serializer.data, status=201)
         return Response(serializer.data, status=status.HTTP_201_CREATED)
      #return JsonResponse(serializer.errors, status=400)
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# This view corresponds to an individual snippet instance and can be used to retrieve, update or delete a snippet.
@csrf_exempt
@api_view(['GET', 'PUT', 'DELETE'])
def snippet_detail(request, pk, format=None):
   """
   Retreive, update or delete a code snippet
   """
   # check if a snippet exist
   try:
      snippet = Snippet.objects.get(pk=pk)
   except Snippet.DoesNotExist:
      #return HttpResponse(status=404)
      return Response(status=status.HTTP_404_NOT_FOUND)

   # get request for a snippet
   if request.method == 'GET':
      serializer = ModelSnippetSerializer(snippet)
      #return JsonResponse(serializer.data)
      return Response(serializer.data)

   # update a snippet using the PUT method
   elif request.method == 'PUT':
      #data = JSONParser().parse(request)
      #serializer = ModelSnippetSerializer(snippet, data=data)
      serializer = ModelSnippetSerializer(snippet, data=request.data)
      if serializer.is_valid():
         serializer.save()
         #return JsonResponse(serializer.data)
         return Response(serializer.data)
      #return JsonResponse(serializer.errors, status=400)
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

   # delete a snippet using the DELETE method
   elif request.method == 'DELETE':
      snippet.delete()
      #return HttpResponse(status=204)
      return Response(status=status.HTTP_204_NO_CONTENT)