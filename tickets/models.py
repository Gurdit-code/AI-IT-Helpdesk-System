from django.db import models


class Ticket(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=50)

    priority = models.CharField(max_length=20,default="Medium")
    status = models.CharField(max_length=20,default="Open")
    technician = models.CharField(max_length=100,blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title