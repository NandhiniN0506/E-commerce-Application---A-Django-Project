from django.db import models
from django.contrib.contenttypes.models import ContentType 
from django.contrib.contenttypes.fields import GenericForeignKey
# Create your models here.
class Tag(models.Model):
    label  = models.CharField(max_length=50)

class TaggedItem(models.Model):
    tag = models.ForeignKey(Tag,on_delete=models.CASCADE)
    #Defining a generic relation to a content type
    #WE need to define 3 fiels : 
    #1. content_type : This will store the type of the object.
    #2. object_id : This will store the id of the object.
    #3. content_object : This will store the actual object.
    products = models.ForeignKey(ContentType , on_delete = models.CASCADE )
    object_id = models.PositiveBigIntegerField()
    content_type = GenericForeignKey('products' , "object_id")