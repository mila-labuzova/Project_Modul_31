from django.urls import path
from .views import (
    AdList, AdDetail, AdCreate, AdEdit, AdDelete, AuthorResponsesList,
    accept_response, reject_response
)

urlpatterns = [
    path('', AdList.as_view(), name='ads'),
    path('<int:pk>/', AdDetail.as_view(), name='ad'),
    path('create/', AdCreate.as_view(), name='ad_create'),
    path('<int:pk>/edit/', AdEdit.as_view(), name='ad_edit'),
    path('<int:pk>/delete/', AdDelete.as_view(), name='ad_delete'),
    path('my_responses/', AuthorResponsesList.as_view(), name='my_responses'),
    path('response/<int:pk>/accept/', accept_response, name='accept_response'),
    path('response/<int:pk>/reject/', reject_response, name='reject_response'),
]