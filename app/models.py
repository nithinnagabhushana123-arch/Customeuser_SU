from django.db import models
from django.contrib.auth.models import AbstractBaseUser,BaseUserManager,PermissionsMixin

# Create your models here.

class CustomUserManager(BaseUserManager):
    def create_user(self,email,firstname,lastname,password = None):
        if not email:
            raise ValueError('Email must be provided')
        
        nemail = self.normalize_email(email)
        UO = self.model(email = nemail,firstname = firstname,lastname = lastname)
        UO.set_password(password)
        UO.save()
        return UO
    
    def create_superuser(self,email,firstname,lastname,password):
        UO = self.create_user(email,firstname,lastname,password)
        UO.is_staff = True
        UO.is_superuser = True
        UO.save()

class CustomUser(AbstractBaseUser,PermissionsMixin):
    email = models.EmailField(primary_key=True)
    firstname = models.CharField()
    lastname = models.CharField()
    is_active = models.BooleanField(default = True)
    is_staff = models.BooleanField(default = False)
    is_superuser = models.BooleanField(default = False)

    objects = CustomUserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['firstname', 'lastname']
