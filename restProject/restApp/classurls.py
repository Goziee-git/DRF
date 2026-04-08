from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from restApp import classviews
#from restApp import usermixinviews

urlpatterns = [
    # urls referencing the classviews
    path('', classviews.SnippetList.as_view(), name='snippet-list'),
    path('<int:pk>/', classviews.SnippetDetail.as_view(), name='snippet-detail'),
]
urlpatterns = format_suffix_patterns(urlpatterns)