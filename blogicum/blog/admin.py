"""Настройки админ-зоны для приложения blog."""

from django.contrib import admin

from blog.models import Category, Comment, Location, Post


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'post', 'short_text', 'created_at')
    list_filter = ('created_at', 'author')
    search_fields = ('text', 'author__username', 'post__title')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

    @admin.display(description='Текст')
    def short_text(self, obj):
        return obj.text[:50]


admin.site.register(Category)
admin.site.register(Location)
admin.site.register(Post)
