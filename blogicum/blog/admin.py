from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import Category, Comment, Location, Post

User = get_user_model()

admin.site.unregister(User)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('id', 'username', 'email', 'first_name',
                    'last_name', 'posts_count')
    search_fields = ('username', 'email')
    list_filter = ('username', 'email')
    list_display_links = ('username', 'id')
    list_per_page = 10 # пагинация в админке
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Личная информация', {'fields': ('first_name', 'last_name')})
    )

    @admin.display(description='Постов у пользователя')
    def posts_count(self, obj):
        return obj.posts.count()


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    search_fields = ('text', )
    list_display = ('id', 'title', 'author', 'text', 'category',
                    'pub_date', 'location', 'is_published', 'created_at',
                    'image')
    list_display_links = ('title',)
    list_editable = ('category', 'is_published', 'location') # is_published  = можно ставить черновик/возвращать
    list_filter = ('created_at', )
    list_per_page = 10
    empty_value_display = '-пусто-'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('title', )
    list_display = ('pk', 'title', 'description', 'slug',
                    'is_published', 'created_at')
    list_editable = ('slug', 'is_published')
    list_filter = ('created_at', )
    list_per_page = 10
    empty_value_display = '-пусто-'


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    search_fields = ('name', )
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published', )
    list_filter = ('created_at', )
    list_per_page = 10
    empty_value_display = '-пусто-'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin): # регистрация модели Comment
    list_display = ('id', 'author', 'post', 'created_at')
    list_filter = ('created_at', )
    search_fields = ('text', )
    list_per_page = 10
    empty_value_display = '-пусто-'