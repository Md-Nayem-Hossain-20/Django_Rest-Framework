from django.shortcuts import render

from .models import Aiquest

from . serializers import AiquestSerializer

from . modelSerializers import AiquestSerializer

from rest_framework.renderers import JSONRenderer
from rest_framework.parsers import JSONParser

# for Get_method using API_VIEW
from rest_framework.decorators import api_view
from rest_framework.response import Response

# For class based View
from rest_framework.views import APIView


from django.http import HttpResponse

from django.views.decorators.csrf import csrf_exempt

import io


# Model MIXIN

from .models import Aiquest
from . serializers import AiquestSerializer
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin


# ListCreateAPIView
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

# Model Viewset
from rest_framework import viewsets


from rest_framework.permissions import IsAdminUser

# Create your views here.

# Model Mixin view

class AiquestList(GenericAPIView, ListModelMixin):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)


# Create Model Mixin
class AimodelMixinCreate(GenericAPIView, CreateModelMixin):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


# Retrive Model Mixin
class AimodelMixinRetrive(GenericAPIView, RetrieveModelMixin):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer

    def get(self, request,*args,**kwargs):
        return self.retrieve(request,*args,**kwargs)
    
#Update Model Mixin
class AimodelMixinUpdate(GenericAPIView, UpdateModelMixin):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer

    def put(self, request,*args,**kwargs):
        return self.update(request,*args,**kwargs)

#Destroy Model Mixin

class AimodelMixinDelete(GenericAPIView, DestroyModelMixin):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer

    def delete(self,request,*args,**kwargs):
        return self.destroy(request,*args,**kwargs)

# CRUD operation using ModelMixin
class AiCL(GenericAPIView, ListModelMixin, CreateModelMixin, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class AiRUD(GenericAPIView,RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)
    
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)
    
    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)


class Aiquest_List_Create(ListCreateAPIView):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer


class Aiquest_Retrive_Update_Delete(RetrieveUpdateDestroyAPIView):
    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer


#Model View Set
class model_view_set(viewsets.ModelViewSet):
    # List, Create, Delete, UPDATE, Partial update

    queryset = Aiquest.objects.all()
    serializer_class = AiquestSerializer
    permission_classes = [IsAdminUser]



#Class Based View

class AiquestCreate(APIView):
    def get(self, request, pk=None,format=None):
        id = pk
        if id is not None:
            #complex data
            ai = Aiquest.objects.get( id=id ) 
            # python dict
            serializer = AiquestSerializer(ai)
            return Response(serializer.data)
        
        #complex data
        ai = Aiquest.objects.all()
        #python dict
        serializer = AiquestSerializer(ai, many = True)
        return Response(serializer.data)
    
    
    def post(self, request, format=None):
        serializer = AiquestSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg' : 'Successfully insert data.'})
        return Response(serializer.errors)
    
    def put(self, request, pk, format=None):
        id = pk
        ai = Aiquest.objects.get(pk = id)
        serializer = AiquestSerializer(ai, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Full data updated.'})
        return Response(serializer.errors)
    
    def patch(self, request, pk,format=None):
        id = pk
        ai = Aiquest.objects.get(pk = id)
        serializer = AiquestSerializer(ai, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Partial data updated.'})
        return Response(serializer.errors)
    
    def delete(self, request, pk,format=None):
        id = pk
        ai = Aiquest.objects.get(pk=id)
        ai.delete()
        return Response({'msg':'Sucessfully deleted data.'})






# Function Based View

@api_view(['GET','POST','PUT','PATCH','DELETE'])
def aimodelquest_create(request, pk = None):
    if request.method == 'GET':
        id = pk
        if id is not None:
            #complex data
            ai = Aiquest.objects.get( id=id ) 
            # python dict
            serializer = AiquestSerializer(ai)
            return Response(serializer.data)
        
        #complex data
        ai = Aiquest.objects.all()
        #python dict
        serializer = AiquestSerializer(ai, many = True)
        return Response(serializer.data)
    
    if request.method == 'POST':
        serializer = AiquestSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg' : 'Successfully insert data.'})
        return Response(serializer.errors)
    
    if request.method == 'PUT':
        id = pk
        ai = Aiquest.objects.get(pk = id)
        serializer = AiquestSerializer(ai, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Full data updated.'})
        return Response(serializer.errors)
    
    if request.method == 'PATCH':
        id = pk
        ai = Aiquest.objects.get(pk = id)
        serializer = AiquestSerializer(ai, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Partial data updated.'})
        return Response(serializer.errors)
    
    if request.method == 'DELETE':
        id = pk
        ai = Aiquest.objects.get(pk=id)
        ai.delete()
        return Response({'msg':'Sucessfully deleted data.'})





# Queryset
def aiquest_info(request):
    #complex data

    ai = Aiquest.objects.all()

    #python dict

    serializer = AiquestSerializer(ai, many = True)


    # Render to Json 
    json_data = JSONRenderer().render(serializer.data)
    # Json sent to User
    return HttpResponse(json_data, content_type = 'application/json')



def aiquest_ins(request, pk):
    #complex data

    ai = Aiquest.objects.get(id = pk)

    #python dict

    serializer = AiquestSerializer(ai)


    # Render to Json 
    json_data = JSONRenderer().render(serializer.data)
    # Json sent to User
    return HttpResponse(json_data, content_type = 'application/json')



@csrf_exempt
def aiquest_create(request):
    if request.method == 'POST':
        json_data = request.body
        #json to stream
        stream = io.BytesIO(json_data)
        #stream to python
        pythondata = JSONParser().parse(stream)
        #python to complex
        serializer = AiquestSerializer(data = pythondata )
        if serializer.is_valid():
            serializer.save()
            res = {'msg': 'Successfully insert data.'}
            json_data = JSONRenderer().render(res)

            return HttpResponse(json_data, content_type = 'application.json')
        json_data = JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data, content_type = 'application.json')
    
    if request.method == 'PUT':
        json_data = request.body

        # Json to stream
        stream = io.BytesIO(json_data)

        #Stream to Python
        pythondata = JSONParser().parse(stream)
        id = pythondata.get('id')

        aiq = Aiquest.objects.get(id = id)
        serializer = AiquestSerializer(aiq, data = pythondata, partial = True)
        if serializer.is_valid():
            serializer.save()
            res = {'msg': 'Successfully updated data.'}
            json_data = JSONRenderer().render(res)

            return HttpResponse(json_data, content_type = 'application.json')
        json_data = JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data, content_type = 'application.json')


    if request.method == 'DELETE':
        json_data = request.body
        #json to stream
        stream = io.BytesIO(json_data)
        #stream to python
        pythondata = JSONParser().parse(stream)
        id = pythondata.get('id')
        aiq = Aiquest.objects.get(id = id)
        aiq.delete()
        res = {'msg' : 'Successfully deleted data.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type = 'application.json')
    


