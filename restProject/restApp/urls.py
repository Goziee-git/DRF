from django.urls import path
from restApp import views, usermixviews
#import for format suffix fixes
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
   path('', usermixviews.UserList.as_view(), name='root-user-list'),
   path("restApp/", views.snippet_list, name='snippet-list'),
   path("restApp/<int:pk>/", views.snippet_detail, name='snippet-detail'),
   path("snippets/", usermixviews.SnippetList.as_view(), name='snippet-list'),
   path("snippets/<int:pk>/", usermixviews.SnippetDetail.as_view(), name='snippet-detail'),
   path("users/", usermixviews.UserList.as_view(), name='user-list'),
   path("users/register/", usermixviews.user_registeration, name='user-register'),
   path("users/<int:pk>/", usermixviews.UserDetail.as_view(), name='user-detail'),

]

# updating urls to append a set of format_suffix_patterns in addition to existing urls
urlpatterns = format_suffix_patterns(urlpatterns)