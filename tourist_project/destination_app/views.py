from django.contrib import messages
import requests
from django.core.paginator import Paginator, EmptyPage, InvalidPage
from django.shortcuts import render, redirect

# Create your views here.
from rest_framework import viewsets, generics
from rest_framework.parsers import MultiPartParser, FormParser

from .forms import DestinationForm
from .models import Destination
from .serializers import DestinationSerializer

class DestinationCreateView(generics.ListCreateAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

class DestinationDetailView(generics.RetrieveAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

class DestinationUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

class DestinationDeleteView(generics.DestroyAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

class DestinationSearchView(generics.ListAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

    def get_queryset(self):
        name=self.kwargs.get('name')
        return Destination.objects.filter(place_name__icontains=name)



def Create_Destination(request):
    if request.method == 'POST':
        form=DestinationForm(request.POST,request.FILES)
        if form.is_valid():
            try:
                form.save()
                api_url='http://127.0.0.1:8000/DestinationCreate/'
                data=form.cleaned_data
                files={'image':request.FILES['image']}
                response = requests.post(api_url, data=data,files=files)
                if response.status_code==400:
                    messages.success(request,'Destination Created')
                    return redirect('/')
                else:
                    messages.error(request,' Failed to Create Destination')
            except requests.RequestException as e:
                messages.error(request,' Error during API request')
        else:
            messages.error(request,' Form is not valid')
    else:
        form=DestinationForm()
    return render(request,'Create_Destination.html',{'form':form})

def Detail_Destination(request,id):
    api_url=f'http://127.0.0.1:8000/DestinationDetail/{id}'
    response = requests.get(api_url)
    if response.status_code==200:
        data=response.json()
    return render(request,'Detail_Destination.html',{'data':data})
def Home(request):

    if request.method == 'POST':
        search=request.POST.get('search')
        api_url=f'http://127.0.0.1:8000/DestinationSearch/{search}/'
        try:
            response = requests.get(api_url)
            print(response.status_code)
            if response.status_code == 200:
                data=response.json()
            else:
                data=None
        except requests.RequestException as e:
            data=None
        return render(request, 'index.html', {'data': data})
    else:
        api_url='http://127.0.0.1:8000/DestinationCreate/'
        try:
            response = requests.get(api_url)
            if response.status_code == 200:
                data=response.json()
                original_data=data
                paginator = Paginator(original_data, 2)
                try:
                    page=int(request.GET.get('page',1))
                except:
                    page=1

                try:
                    destinations = paginator.page(page)
                except (EmptyPage, InvalidPage):
                    destinations=Paginator.page(paginator.num_pages)
                context={
                    'original_data': original_data,
                    'destinations': destinations,
                }
                return render(request, 'home.html', context)
            else:
                return render(request, 'home.html',{'error_message':f'error :{response.status_code}'})
        except requests.RequestException as e:
            return render(request, 'home.html',{'error_message':f'error :{str(e)}'})
def update_destination(request, id):
    api_url = f'http://127.0.0.1:8000/DestinationUpdate/{id}/'

    if request.method == "POST":
        place_name   = request.POST.get("place_name")
        weather      = request.POST.get("weather")
        state        = request.POST.get("state")
        district     = request.POST.get("district")
        google_map   = request.POST.get("google_map_link")
        description  = request.POST.get("description")
        image_file   = request.FILES.get("image")

        data = {
            "place_name": place_name,
            "weather": weather,
            "state": state,
            "district": district,
            "google_map_link": google_map,
            "description": description,
        }
        files = {}
        if image_file:
            files["image"] = image_file

        response = requests.put(api_url, data=data, files=files)

        if response.status_code in (200, 202):
            messages.success(request, "Destination updated successfully")
            return redirect("/")
        else:
            messages.error(request, f"Update error: {response.status_code}")

    # GET → load existing destination
    response = requests.get(api_url)
    if response.status_code != 200:
        messages.error(request, "Could not load destination")
        return redirect("/")

    destination = response.json()
    return render(request, "Update_Destination.html", {"destination": destination})
def delete_destination(request, id):
    api_url = f'http://127.0.0.1:8000/DestinationDelete/{id}/'
    response = requests.delete(api_url)
    if request.method == 'POST':
        requests.delete(api_url)
        return redirect('/')
        print(f'Item with {id} deleted')
    else:
        print(f'Failed to delete item.Status Code{response.status_code}')
    return render(request, 'Delete_Destination.html')
