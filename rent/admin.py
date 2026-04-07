from django.contrib import admin
from rent.models import Category,Rent, RentImage

# Register your models here.
admin.site.register(Category)
admin.site.register(Rent)
admin.site.register(RentImage)