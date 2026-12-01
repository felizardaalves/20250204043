from django.db import models

class Profile(models.Model):
    full_name = models.CharField(max_length=100)
    title = models.CharField(max_length=100, default='Estudante Engenharia - UNTL')
    bio = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=100, default='Dili, Timor-Leste')
    photo = models.CharField(max_length=200, default='liza.jpg')
    def _str_(self):
        return self.full_name

class Education(models.Model):
    institution = models.CharField(max_length=200)
    level = models.CharField(max_length=100)
    start_year = models.CharField(max_length=20)
    end_year = models.CharField(max_length=20)
    description = models.TextField()
    def _str_(self):
        return self.institution

class Skill(models.Model):
    name = models.CharField(max_length=50)
    percent = models.IntegerField(default=80)
    def _str_(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    technologies = models.CharField(max_length=200)
    link = models.URLField(blank=True)
    def _str_(self):
        return self.title

class Experience(models.Model):
    company = models.CharField(max_length=200)
    position = models.CharField(max_length=100)
    start_date = models.CharField(max_length=20)
    end_date = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    def _str_(self):
        return self.company

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def _str_(self):
        return f"{self.name} - {self.subject}"