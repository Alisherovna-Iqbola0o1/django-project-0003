from django.contrib import admin
from .models import Post, PostView, PostComment

class PostAdmin(admin.ModelAdmin):
    readonly_fields = ('views_count', 'total_comments')

@admin.register(Post)
class PostAdmin(admin.ModelAdmin): 
    list_display = ('title','user','views_count','created_at') 
    search_fields = ('title','user__username')

@admin.register(PostView)
class PostViewAdmin(admin.ModelAdmin): 
    list_display = ('post','user','created_at')
    search_fields = ('post__title','user__username')

@admin.register(PostComment)
class PostCommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'user', 'comment', 'created_at')
    search_fields = ('post__title', 'user__username', 'comment')
