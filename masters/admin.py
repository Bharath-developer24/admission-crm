from django.contrib import admin

# Register your models here.
from .models import Institution, Campus, Department, Program, Quota

admin.site.register(Institution)
admin.site.register(Campus)
admin.site.register(Department)
admin.site.register(Program)
admin.site.register(Quota)