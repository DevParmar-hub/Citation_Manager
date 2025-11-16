from django.db import models

class Reference(models.Model):
    REF_TYPES = [
        ('Book', 'Book'),
        ('Research Paper', 'Research Paper'),
        ('Article', 'Article'),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    year = models.IntegerField()
    ref_type = models.CharField(max_length=50, choices=REF_TYPES, default='Book')
    pages = models.CharField(max_length=50, blank=True)
    doi = models.CharField(max_length=100, blank=True)
    file = models.FileField(upload_to='references/', blank=True, null=True)

    def __str__(self):
        return self.title
    
    
class Project(models.Model):
    name = models.CharField(max_length=200)
    references = models.ManyToManyField(Reference, blank=True)

    def __str__(self):
        return self.name
