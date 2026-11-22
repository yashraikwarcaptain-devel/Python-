from django.db import models

#makemigrations -create changes and storer in a file
#migrate - apply the pending changes created by makemigrations
class Contact(models.Model):
    first_name = models.CharField(max_length=122)
    last_name = models.CharField(max_length=122)
    username = models.CharField(max_length=122)
    city = models.CharField(max_length=122)
    state = models.CharField(max_length=122)
    zip_code = models.CharField(max_length=20)
    date = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
