from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    venue = models.CharField(max_length=200)
    organizer = models.CharField(max_length=200)
    tickets = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    poster = models.ImageField(upload_to='event_posters/', null=True, blank=True)
    payment = models.ImageField(upload_to='payment_qr/', null=True, blank=True)
    def __str__(self):
        return self.title
    
class Customer(models.Model):
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
    repassword = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    
    
    def __str__(self):
        return self.fname + " " + self.lname
    
    
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    event = models.ForeignKey("Event", on_delete=models.CASCADE)  
    purchaser_name = models.CharField(max_length=200)
    mobile_number = models.CharField(max_length=15)
    tickets_booked = models.IntegerField()
    amount = models.FloatField()
    payment_slip = models.ImageField(upload_to='payment_slips/', null=True, blank=True)


    def __str__(self):
        return f"{self.event.title} - {self.purchaser_name} ({self.tickets_booked})"
