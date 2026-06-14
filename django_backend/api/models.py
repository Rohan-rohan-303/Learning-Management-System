from django.db import models
from django.contrib.auth.hashers import make_password,check_password
##here many-one relation ma many ko part ma foreign key rakhna aru ma narakhda nai better 
class User(models.Model):
    _id = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Contact_Number = models.CharField(max_length=20)
    Password = models.CharField(max_length=100)
    Account = models.CharField(max_length=100)
    Active = models.BooleanField()
    Approve = models.BooleanField()
    Profile = models.ForeignKey('Profile',on_delete=models.CASCADE)
    CourseProgres = models.ForeignKey('CourseProgres',on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)

    def save(self, *args, **kwargs):
        if self.Password and not self.Password.startswith('pbkdf2_sha256'):
            self.Password = make_password(self.Password)
        super().save(*args, **kwargs)
    class Meta:
        db_table = 'User'

class Invoice(models.Model):
    _id = models.AutoField(primary_key=True)
    Users = models.ForeignKey('User', on_delete=models.CASCADE)
    courseName = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    address = models.CharField(max_length=100)
    pincode = models.CharField(max_length=20)
    courseID = models.ManyToManyField('Course')

    class Meta:
        db_table = "Invoice"

class Course(models.Model):
    _id = models.AutoField(primary_key = True)
    courseName = models.CharField(max_length=100)
    courseDiscription = models.CharField(max_length=100)
    WhatYouWillLearn = models.CharField(max_length=1000)
    courseContent = models.ForeignKey('Section', on_delete=models.CASCADE)
    Rating_and_Review = models.ManyToManyField('Rating_and_Review')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    thumbnail = models.CharField(max_length=100)
    Tag = models.ForeignKey('Tag', on_delete=models.CASCADE)
    StudentsEnrolled = models.ManyToManyField('User')

    class Meta:
        db_table = "Course"

class Profile(models.Model):
    _id = models.AutoField(primary_key=True)
    gener = models.CharField(max_length=20)
    dob = models.CharField(max_length=20)
    about = models.CharField(max_length=1000)
    contactNumber = models.CharField(max_length=20)

    class Meta:
        db_table = "Profile"

class CourseProgres(models.Model):
    _id = models.AutoField(primary_key=True)
    completedVideos = models.ManyToManyField('SubSection')

    class Meta:
        db_table = "CourseProgres"

class Section(models.Model):
    _id = models.AutoField(primary_key=True)
    SubSection = models.ForeignKey('SubSection', on_delete=models.CASCADE)
    sectionName =models.CharField(max_length=100)

    class Meta:
        db_table = "Section"

class Rating_and_Review(models.Model):
    _id = models.AutoField(primary_key=True)
    rating = models.DecimalField(max_digits=10, decimal_places=2)
    review = models.CharField(max_length=1000)

    class Meta:
        db_table = "Rating_and_Review"

class Tag(models.Model):
    _id = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=100)
    Description = models.CharField(max_length=1000)

    class Meta:
        db_table = "Tag"

class SubSection(models.Model):
    _id = models.AutoField(primary_key=True)
    Title = models.CharField(max_length=100)
    timeDuration =models.CharField(max_length=20)
    description = models.CharField(max_length=1000)
    videoUrl = models.URLField()
    additionalUrl = models.URLField()

    class Meta:
        db_table = "SubSection"

