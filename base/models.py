from django.db import models

class Barbershop(models.Model):
   service_name=models.CharField(max_length=20)  
   price=models.DecimalField(max_digits=10,decimal_places=2)
   created_at=models.DateTimeField(auto_now_add=True)
   contact=models.CharField(max_length=20,null=True,blank=True)
   
   class Meta:
      verbose_name_plural='Barbershop'
  
   def __str__(self):
         return self.service_name
   
    
