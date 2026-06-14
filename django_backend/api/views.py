from .serializer import UserSerializer,CourseSerializer,TagSerializer,SubSectionSerializer,SectionSerializer,Rating_and_ReviewSerializer,InvoiceSerializer,ProfileSerializers
from .models import User,Course,Tag, SubSection,Section,Profile,Rating_and_Review,Invoice
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from  django.contrib.auth.hashers import make_password
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.core.mail  import send_mail
import random
from django.conf import settings
from django.shortcuts import get_object_or_404
from rest_framework import permissions
from rest_framework import status
import cloudinary.uploader
from django.conf import settings
from rest_framework.decorators import api_view, permission_classes
class CustomePermission(permissions.BasePermission):
    pass

@api_view(['POST'])
def sendotp(request):
    email = request.data.get('email')
    username = request.data.get('username')
    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=status.HTTP_400_BAD_REQUEST)
    
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid(raise_exception=True):
        user = serializer.save()
        user.is_active = False 
        
        otp_code = ''.join([str(random.randint(0, 9)) for _ in range(5)])
        email_body = f"Your verification code is: {otp_code}"
        
        send_mail(
            'Verification Code', 
            email_body, 
            settings.EMAIL_HOST_USER, 
            [email], 
            fail_silently=False
        )
        
        user.otp = otp_code
        user.save()
        return Response("OTP sent successfully", status=status.HTTP_200_OK)

@api_view(['POST'])
def signup(request):
    email = request.data.get('email')
    otp = request.data.get('otp')
    if user.otp == otp:
        user.is_active = True
        user.save()
        return Response("Email is verified", status=status.HTTP_200_OK)
    return Response("Invalid OTP", status=status.HTTP_400_BAD_REQUEST)


class MyTokenObtainPairViewSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls,user):
        token = super().get_token(user)
        token['username'] = user.username
        return token
class login(TokenObtainPairView):
    serializer_class = MyTokenObtainPairViewSerializer


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def resetpassword(request):
    if request.method == "PUT":
        User.objects.filter(id=request.user.id).update(password=make_password(request.data["password"]))
        return Response({"message":"password updated successfully"}, status=200)
    


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getUserDetails(request):
    user = get_object_or_404(User,id=request.user.id)
    serializer = UserSerializer(user)
    return Response(serializer.data)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getEnrolledCourses(request):
    user = get_object_or_404(User,id=request.user.id)
    course = Course.objects.filter(studentsEnrolled=user.id)
    serializers = CourseSerializer(course , many=True)
    return Response(serializers.data,status=200)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def instructorDashboard(request):
    courses = Course.objects.filter(instructor=request.user)
    serializer = CourseSerializer(courses, many=True)
    return Response(serializer.data, status=200)

# GET_ALL_COURSE                         api/v1/course/getAllCourses
@api_view(['GET'])
def getAllCourses(request):
    courses = Course.objects.all()
    serializer = CourseSerializer(courses,many=True)
    return Response(serializer.data,status=200)

# COURSE_DETAILS                         api/v1/course/getCourseDetails
@api_view(['GET'])
def getCourseDetails(request,pk=None):
    course = get_object_or_404(Course,pk=pk)
    serializer = CourseSerializer(course)
    return Response(serializer.data,status=200)
# EDIT_COURSE                            api/v1/course/editCourse
@api_view(['PUT'])
def editCourse(request,pk=None):
    course = get_object_or_404(Course,pk=pk)
    serializer = CourseSerializer(course,data=request.data)
    if serializer.is_valid():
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
@permission_classes([IsAuthenticated])
def createCourse(request):
    serializer = CourseSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(instructor=request.user)
        return Response({"message":"Course is registered"},status=200)
    return Response(serializer.errors,status=400)

# CREATE_SECTION                         api/v1/course/addSection

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def createSection(request):
    serializer = SectionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"Course is registered"})
    return Response(serializer.errors,status=400)

# CREATE_SUBSECTION                      api/v1/course/addSubSection

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def addSubSection(request):
    serializer = SubSectionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors, status=400)

# UPDATE_SECTION                         api/v1/course/updateSection

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def updateSection(request,pk=None):
    section = get_object_or_404(Section,pk=pk)
    serializer = SectionSerializer(section,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)

# UPDATE_SUBSECTION                      api/v1/course/updateSubSection

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def updateSubSection(request, pk=None):
    subsection = get_object_or_404(SubSection,pk=pk)
    serializer = SubSectionSerializer(subsection,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)
# GET_ALL_INSTRUCTOR_COURSES             api/v1/course/getInstructorCourses

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getInstructorCourses(request):
    user = get_object_or_404(User,id=request.user.id)
    course = Course.objects.filter(instructor=user.id)
    serializer = CourseSerializer(course,many=True)
    return Response(serializer.data, status=200)

# DELETE_SECTION                         api/v1/course/deleteSection

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def deleteSection(request,pk=None):
    section = get_object_or_404(Section,pk=pk)
    section.delete()
    return Response({"message":"Section is deleted"},status=200)


# DELETE_SUBSECTION                      api/v1/course/deleteSubSection

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def deleteSubSection(request,pk=None):
    subsection = get_object_or_404(SubSection,pk=pk)
    subsection.delete()
    return Response({"message":"Subsection is deleted"}, status=200)

# DELETE_COURSE                          api/v1/course/deleteCourse

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def deleteCourse(request,pk=None):
    course = get_object_or_404(Course,pk=pk)
    if course.instructor != request.user:
        return Response({"error":"You donn't have permission to delete this course"},status=403)
    course.delete()
    return Response({"message":"Course is deleted"},status=200)

# GET_FULL_COURSE_DETAILS_AUTHENTICATED  api/v1/course/getFullCourseDetails

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getFullCourseDetails(request,pk=None):
    course = get_object_or_404(Course,pk=pk)
    serializer = CourseSerializer(course)
    return Response(serializer.data,status=200)
# LECTURE_COMPLETION                     api/v1/course/updateCourseProgress

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def updateCourseProgress(request,pk=None):
    course = get_object_or_404(Course,pk=pk)
    serializer = CourseSerializer(course,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors,status=400)
# CREATE_RATING                          api/v1/course/createRating

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def createRating(request):
    serializer = Rating_and_ReviewSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors, status=400)

# COURSE_PAYMENT             api/v1/payment/capturePayment

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def capturePayment(request):
    serializer = InvoiceSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=200)
    return Response(serializer.errors,status=400)
# COURSE_VERIFY              api/v1/payment/verifyPayment

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def verifyPayment(request):
    pass
# SEND_PAYMENT_SUCCESS_EMAIL api/v1/payment/sendPaymentSuccessEmail

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def sendPaymentSuccessEmail(request):
    pass

# REVIEWS_DETAILS api/v1/course/getReviews
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getReviews(request,pk=None):
    course = get_object_or_404(Course,pk=pk)
    reviews = Rating_and_Review.objects.filter(course=course)
    serializer = Rating_and_ReviewSerializer(reviews,many=True)
    return Response(serializer.data,status=200)

# CATEGORIES api/v1/course/showAllCategories

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def showAllCategories(request):
    tag = Tag.objects.all()
    serializer = TagSerializer(tag,many=True)
    return Response(serializer.data,status=200)

# CATALOG_PAGE_DATA api/v1/course/getCategoryPageDetails
@api_view(['GET'])
def getCategoryPageDetails(request,pk=None):
    tag = get_object_or_404(Tag,pk=pk)
    serializer = TagSerializer(tag)
    return Response(serializer.data,status=200)

# UPDATE_PROFILE           api/v1/profile/updateProfile
@api_view(['PUT'])
def updateProfile(request):
    profile = get_object_or_404(Profile,user=request.user)
    serializer = ProfileSerializers(profile,data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response("Profile is updated",status=200)
    return Response(serializer.errors, status=400)
# CHANGE_PASSWORD          api/v1/auth/changepassword

# DELETE_PROFILE           api/v1/profile/deleteProfile
@api_view(['DELETE'])
def deleteProfile(request):
    profile = get_object_or_404(Profile,id=request.user)
    profile.delete()
    return Response("Profile is deleted", status=200)


# Route: api/v1/reach/contact
@api_view(['POST'])
def contact(request):
    first_name = request.data.get('firstName', '')
    last_name = request.data.get('lastName', '')
    email = request.data.get('email')
    phone_number = request.data.get('phoneNumber', '')
    message = request.data.get('message')
    if not email or not message:
        return Response({"error": "Email and Message fields are required inputs."},status=400)
    client_subject = "We received your message! — StudyNotion Support"
    client_body = (
        f"Hi {first_name},\n\n"
        f"Thank you for reaching out to StudyNotion. We have successfully logged your inquiry "
        f"and our operations team will review it shortly.\n\n"
        f"Your Message Summary:\n\"{message}\"\n\n"
        f"Best Regards,\nStudyNotion Team"
    )
    admin_subject = f"New Support Ticket from {first_name} {last_name}"
    admin_body = (
        f"You received a new inquiry from the StudyNotion contact form:\n\n"
        f"Name: {first_name} {last_name}\n"
        f"Email Address: {email}\n"
        f"Phone Number: {phone_number}\n"
        f"Inquiry Content:\n{message}"
    )

    try:
        send_mail(
            subject=client_subject,
            message=client_body,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False
        )
        send_mail(subject=admin_subject,message=admin_body,from_email=settings.EMAIL_HOST_USER,recipient_list=[settings.EMAIL_HOST_USER],fail_silently=False
        )        
        return Response({"message": "Inquiry recorded and emails dispatched successfully."},status=200)
    except Exception as e:
        return Response({"error": "Failed to route notification emails.", "details": str(e)},status=500)


#  api/v1/profile/updateDisplayPicture
@api_view(['PUT'])
@permission_classes([IsAuthenticated])  
def updateDisplayPicture(request):
    display_picture = request.FILES.get('displayPicture')
    if not display_picture:
        return Response({"error": "No image file provided under the key 'displayPicture'."},status=400)
    profile = get_object_or_404(Profile, user=request.user)
    try:
        upload_result = cloudinary.uploader.upload(display_picture,folder="StudyNotion/Profiles",overwrite=True,resource_type="image")
        secure_url = upload_result.get('secure_url')
        serializer = ProfileSerializers(profile, data={'image': secure_url}, partial=True)    
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Display picture updated successfully.","imageUrl": secure_url,"data": serializer.data}, status=200)
        return Response(serializer.errors, status=400)
    except Exception as e:
        return Response({"error": "Media cloud asset upload loop crashed.", "details": str(e)}, status=500)


@api_view(['PUT'])
def changePassword(request):
    pass