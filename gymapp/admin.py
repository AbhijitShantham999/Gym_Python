from django.contrib import admin
from .models import Plan, Member, Payment

admin.site.register(Plan)
admin.site.register(Member)
admin.site.register(Payment)