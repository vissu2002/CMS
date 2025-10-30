from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title','author','published','created')
    prepopulated_field = {'slug':('title',)}

# Register your models here.
