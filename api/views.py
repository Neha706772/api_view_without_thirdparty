from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer
from rest_framework import status

@api_view(['GET','POST','PUT','PATCH','DELETE'])
def studentapi(request,pk=None):
    if request.method =='GET':
        id = pk
        if id is not None:
            stu=Student.objects.get(id=id)
            serilizer=StudentSerializer(stu)
            return Response(serilizer.data)
        stu=Student.objects.all()
        serializer=StudentSerializer(stu,many=True)
        return Response(serializer.data)

    if request.method=='POST':
        serilizer=StudentSerializer(data=request.data)
        if serilizer.is_valid():
            serilizer.save()
            return Response({'msg':'Data Created!'},status=status.HTTP_201_CREATED)
        return Response(serilizer.errors)

    if request.method=='PUT':
        id = pk
        stu=Student.objects.get(pk=id)
        serializer=StudentSerializer(stu,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Data Completed Updated'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors)

    if request.method=='PATCH':
        id = pk
        stu=Student.objects.get(pk=id)
        serializer=StudentSerializer(stu,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Data Updated'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors)

    if request.method=='DELETE':
        id=pk
        stu=Student.objects.get(pk=id)
        stu.delete()
        return Response({'msg':'Data deleted'})