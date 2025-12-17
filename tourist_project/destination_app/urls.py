from django.urls import path

from destination_app import views

urlpatterns = [
path('DestinationCreate/',views.DestinationCreateView.as_view(), name='destination_create'),
    path('DestinationDetail/<int:pk>/',views.DestinationDetailView.as_view(), name='destination_detail'),
    path('DestinationUpdate/<int:pk>/',views.DestinationUpdateView.as_view(), name='destination_update'),
    path('DestinationDelete/<int:pk>/',views.DestinationDeleteView.as_view(), name='destination_delete'),
    path('DestinationSearch/<str:name>/', views.DestinationSearchView.as_view(), name='destination_search'),

    path('create_destination/',views.Create_Destination,name='create_destination'),
    path('detail_destination/<int:id>/',views.Detail_Destination,name='detail_destination'),
    path('',views.Home,name='home'),
    path('update_destination/<int:id>/',views.update_destination,name='update_destination'),
    path('delete_destination/<int:id>/',views.delete_destination,name='delete_destination'),
]