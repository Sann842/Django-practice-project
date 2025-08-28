from django.db import models

# Create your models here.
class HomePage(models.Model):
    # main section
    image = models.ImageField(upload_to='home/', blank=True)
    main_label = models.CharField(max_length=255, blank=True, null=True)
    mini_title = models.CharField(max_length=255, blank=True, null=True)

    # portfolio section
    title = models.CharField(max_length=255, blank=True, null=True)
    portfolio_image = models.ImageField(upload_to='home/', blank=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    # about section
    main = models.CharField(max_length=50, blank=True, null=True)
    about_description = models.CharField(max_length=500, blank=True, null=True)

    #contact section
    fullname = models.CharField(max_length=100, blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)
    phonenumber = models.IntegerField( blank=True, null=True)
    message = models.CharField(max_length=500, blank=True, null=True)

    # footer section
    address = models.CharField(max_length=255, blank=True, null=True)
    links = models.TextField(blank=True)
    mini_desc = models.CharField(max_length=100, blank=True, null=True)