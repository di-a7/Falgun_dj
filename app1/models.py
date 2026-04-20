from django.db import models

# Create your models here.
class Todolist(models.Model):
   name = models.CharField(max_length=50)
   description = models.TextField()
   status = models.BooleanField(default=False, null=True, blank=True)
   
   def __str__(self):
      return f"{self.name} - {self.status}"



# models ->create migration file (python manage.py makemigrations) -> python manage.py migrate