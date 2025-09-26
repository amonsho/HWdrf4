from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Studend,Course
from .serializers import StudentSerializer,CourseSerializer
from .pagination import StudentPagination,CoursePagination
from .filters import student_filter, course_filter


@api_view(['POST', 'GET'])
def students(request):
    if request.method=='POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method=='GET':
        students = Studend.objects.all()
        students = student_filter(students, request.GET)

        paginator = StudentPagination()
        paginated_students = paginator.paginate_queryset(students,request)


        serializer = StudentSerializer(paginated_students, many=True)
        return paginator.get_paginated_response(serializer.data)


@api_view(['GET', 'PUT', 'DELETE','POST'])
def student(request, pk):
    try:
        student = Studend.objects.get(pk=pk)
    except Studend.DoesNotExist:
        return Response({'error':'not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method=='GET':
        try:
            student = Studend.objects.get(pk=pk, is_deleted=False)
            serializer = StudentSerializer(student)
            return Response(serializer.data)
        except Studend.DoesNotExist:
            return Response({'error':'not found'},status=status.HTTP_204_NO_CONTENT)
        
    if request.method=='PUT':
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method=='DELETE':
        student.delete()
        return Response({'message':'deleted successfully'})
    
    if request.method=='POST':
        student.restore()
        return Response({'message':'restored successfully'})
    



@api_view(['POST','GET'])
def courses(request):
    if request.method=='POST':
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method=='GET':
        courses = Course.objects.all()
        courses = course_filter(courses, request.GET)

        paginator = CoursePagination()
        paginated_courses = paginator.paginate_queryset(courses,request)

        serializer = CourseSerializer(paginated_courses, many=True)
        return paginator.get_paginated_response(serializer.data)


@api_view(['GET','PUT','DELETE','POST'])
def course(request, pk):
    try:
        course = Course.objects.get(pk=pk)
    except Course.DoesNotExist:
        return Response({'error':'not found'},status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        try:
            course = Course.objects.get(pk=pk, is_deleted=False)
            serializer = CourseSerializer(course)
            return Response(serializer.data)
        except Course.DoesNotExist:
            return Response({'error':'not found'},status=status.HTTP_404_NOT_FOUND)
        
    if request.method == 'PUT':
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        course.delete()
        return Response({'message':'deleted successfully'})
    
    if request.method == 'POST':
        course.restore()
        return Response({'message':'restored successfully'})
