from django.db import models


class Duties(models.Model):
    DUTYT_CHOICES = [
        ('Ideation', 'Ideation & Planning'),
        ('Technical', 'Technical/Construction'),
        ('Community', 'Community Engagement & Documentation'),
        ('Cooking', 'Cooking'),
        ('Cleaning', 'Cleaning & Sanitation'),
        ('Buying', 'Buying/Procurement'),
        ('Finance', 'Finance'),
        ('Programs', 'Programs and Activities'),
        ('Security', 'Security and Safety'),
        ('Sports', 'Sports and Recreational'),
    ]
    title = models.CharField(max_length=40, choices=DUTYT_CHOICES)


class Members(models.Model):
    uid = models.CharField(max_length=255, unique=True)
    name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=30, help_text="Include country code, e.g. +234...")
    department = models.CharField(max_length=40)
    duty = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)
