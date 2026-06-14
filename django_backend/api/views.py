from django.rest_framework import Response
from .serializer import UserSerializer,CourseSerializer,TagSerializer,SubSectionSerializer,SectionSerializer,Rating_and_ReviewSerializer,InvoiceSerializer
from .models import User,Course,Tag, SubSection,Section
from rest_framework.decorators import api_view
from django.rest_framework.permissions import IsAuthenticated
from django.contrib.auth.hashers import make_password
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.core.mail  import send_mail
import random
from django.conf import settings
from djanog.cotrib.auth.hashers import make_password
from django.shortcuts import get_object_or_404
from rest_framework import permissions

class CustomePermission(permissions.BasePermission):
    
send_mail(
    'Email Verification Code',
    '',
    settings.EMAIL_HOST_USER,
    [email],
    fail_silently=False,
    html_message=email.body
)


@api_view(['POST'])
def sendotp(request):
    email = request.data.get('email')
    serializer = UserSerializer(data = request.data)
    if serializer.is_valid(raise_exception=True):
        serializer.save()

        otp_code = ''.join([str(random.randint(0,9)) for i in range(5)])
        email_body = f'''<h1>{otp_code}<h1>'''
        send_mail('Expense App Email Verification Code', '', from_email=django_backend/settings.EMAIL_HOST_USER, recipent_list=[email],html_message=email_body)
        user = User.objects.get(email = email)
        user.otp = otp_code
        user.save()
    return Response("Email Send Successfully")


class MyTokenObtainPairViewSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls,user):
        token = super().get_token(user)
        token['username'] = user.username
        return token
class login(TokenObtainPairView):
    serializer_class = MyTokenObtainPairViewSerializer

@api_view(['POST'])
def signup(request):
    email = request.data.get('email')
    otp = request.data.get('otp')
    user = User.objects.get(email=email)
    if user.otp == otp:
        return Response("email is verified")
    return Response("Email is not verified")  

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def resetpassword(request):
    if request.method == "PUT":
        User.objects.filter(id=request.user.id).update(password=make_password(request.data["password"]))
        return Response({"message":"password updated successfully"}, status=200)
    


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getUserDetails(request):
    user = User.objects.get_object_or_404(id=request.user.id)
    serializer = UserSerializer(user, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getEnrolledCourses(request):
    user = User.objects.get(id=request.user.id)
    course = Course.objects.filter(studentsEnrolled=user.id)
    serializers = CourseSerializer(course , many=True)
    return Response(serializers.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def instructorDashboard(request):
    instructor = User.objects.get(id = request.course.instructor)
    serializer = UserSerializer(instructor, many=True)
    return Response(serializer.data)

# GET_ALL_COURSE                         api/v1/course/getAllCourses
@api_view(['GET'])
def getAllCourses(request):
    courses = Course.objects.all()
    serializer = CourseSerializer(courses,many=True)
    return Response(serializer.data,status=200)

# COURSE_DETAILS                         api/v1/course/getCourseDetails
@api_view(['GET'])
def getCourseDetails(request,pk=None):
    course = Course.objects.get(pk=pk)
    serializer = CourseSerializer(course)
    return Response(serializer.data,status=200)
# EDIT_COURSE                            api/v1/course/editCourse
@api_view(['PUT'])
def editCourse(request,pk=None):
    course = Course.objects.get(pk=pk)
    serializer = CourseSerializer(course,data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors, status=400)

# COURSE_CATEGORIES                      api/v1/course/showAllCategories
@api_view(['GET'])
def showAllCategories(request):
    tag = Tag.objects.all()
    serializer = TagSerializer(tag,many=True)
    return Response(serializer.data,status=200)

# CREATE_COURSE                          api/v1/course/createCourse
@api_view(['POST'])
@permission_classes[IsAuthenticated]
def createCourse(request):
    serializer = CourseSerializer(data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response({"message":"Course is registered"})
    return Response(serializer.errors,status=400)

# CREATE_SECTION                         api/v1/course/addSection
@permission_classes[IsAuthenticated]
@api_view(['POST'])
def createSection(request):
    serializer = SectionSerializer(data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response({"message":"Course is registered"})
    return Response(serializer.errors,status=400)

# CREATE_SUBSECTION                      api/v1/course/addSubSection
@permission_classes[IsAuthenticated]
@api_view(['POST'])
def addSubSection(request):
    serializer = SubSectionSerializer(data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors, status=400)

# UPDATE_SECTION                         api/v1/course/updateSection
@permission_classes[IsAuthenticated]
@api_view(['PUT'])
def updateSection(request,pk=None):
    section = Section.objects.get(pk=pk)
    serializer = SectionSerializer(section,data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.erros, status=400)

# UPDATE_SUBSECTION                      api/v1/course/updateSubSection
@permission_classes[IsAuthenticated]
@api_view(['PUT'])
def updateSubSection(request, pk=None):
    subsection = SubSection.objects.get(pk=pk)
    serializer = SubSectionSerializer(subsection,data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)
# GET_ALL_INSTRUCTOR_COURSES             api/v1/course/getInstructorCourses
@permission_classes[IsAuthenticated]
@api_view(['GET'])
def getInstructorCourses(request):
    user = User.objects.get(id=request.user.id)
    course = Course.objects.filter(instructor=user.id)
    serializer = CourseSerializer(course,many=True)
    return Response(serializer.data, status=200)

# DELETE_SECTION                         api/v1/course/deleteSection
@permission_classes[IsAuthenticated]
@api_view(['DELETE'])
def deleteSelection(request,pk=None):
    section = Section.objects.get(pk=pk)
    section.delete()
    return Response({"message":"Section is deleted"},status=200)


# DELETE_SUBSECTION                      api/v1/course/deleteSubSection
@permission_classes[IsAuthenticated]
@api_view(['DELETE'])
def deleteSubSection(request,pk=None):
    subsection = SubSection.objects.get(pk=None)
    subsection.delete()
    return Response({"message":"Subsection is deleted"}, status=200)

# DELETE_COURSE                          api/v1/course/deleteCourse
@permission_classes[IsAuthenticated]
@api_view(['DELETE'])
def deleteCourse(request,pk=None):
    course = Course.objects.get(pk=pk)
    course.delete()
    return Response({"message":"Course is deleted"},status=200)

# GET_FULL_COURSE_DETAILS_AUTHENTICATED  api/v1/course/getFullCourseDetails
@permission_classes[IsAuthenticated]
@api_view(['GET'])
def getFullCourseDetails(request,pk=None):
    course = Course.objects.get(pk=pk)
    serializer = CourseSerializer(course)
    return Response(serializer.data,status=200)
# LECTURE_COMPLETION                     api/v1/course/updateCourseProgress
@permission_classes[IsAuthenticated]
@api_view(['PUT'])
def updateCourseProgress(request,pk=None):
    course = Course.objects.get(pk=pk)
    serializer = CourseSerializer(course,data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors,status=400)
# CREATE_RATING                          api/v1/course/createRating
@permission_classes[IsAuthenticated]
@api_view(['POST'])
def createRating(request):
    serializer = Rating_and_ReviewSerializer(data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors, status=400)

# COURSE_PAYMENT             api/v1/payment/capturePayment
@permission_classes[IsAuthenticated]
@api_view(['POST'])
def capturePayment(request):
    serializer = InvoiceSerializer(data=request.data)
    if serializer.is_ok():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors,status=400)
# COURSE_VERIFY              api/v1/payment/verifyPayment
@permission_classes[IsAuthenticated]
@api_view(['POST'])
def verifyPayment(request):
    pass
# SEND_PAYMENT_SUCCESS_EMAIL api/v1/payment/sendPaymentSuccessEmail
@permission_classes[IsAuthenticated]
@api_view(['POST'])
def sendPaymentSuccessEmail(request):
    pass

# REVIEWS_DETAILS api/v1/course/getReviews
@api_view(['GET'])
@permission_classes[IsAuthenticated]
def getReviews(request,pk=None):
    course = Course.objects.get(pk=pk)
    reviews = Rating_and_Review.objects.filter(course=course)
    serializer = Rating_and_ReviewSerializer(reviews,many=True)
    return Response(serializer.data,stauts=200)

# CATEGORIES api/v1/course/showAllCategories
@permission_classes[IsAuthenticated]
@api_view(['GET'])
def showAllCategories(request):
    tag = Tag.objects.all()
    serializer = TagSerializer(tag,many=True)
    return Response(serializer.data,status=200)

# CATALOG_PAGE_DATA api/v1/course/getCategoryPageDetails

# CONTACT_US api/v1/reach/contact
# UPDATE_DISPLAY_PICTURE   api/v1/profile/updateDisplayPicture
# UPDATE_PROFILE           api/v1/profile/updateProfile
# CHANGE_PASSWORD          api/v1/auth/changepassword
# DELETE_PROFILE           api/v1/profile/deleteProfile