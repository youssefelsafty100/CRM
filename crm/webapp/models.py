from django.db import models

class Categories(models.Model):
    name=models.CharField(max_length=200)
    date=models.DateField(auto_now_add=True)
    def __str__(self):
     return self.name



class Info(models.Model):
  fName = models.CharField(max_length=50)
  lName = models.CharField(max_length=50)
  tall = models.IntegerField()
  weight = models.IntegerField()
  price = models.DecimalField(max_digits=6, decimal_places=2)
  addres = models.CharField(max_length=300)
  categories = models.ManyToManyField(Categories)

  def __str__(self):
        return self.fName
