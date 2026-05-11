from django.contrib import admin
from unfold.admin import ModelAdmin, StackedInline
from unfold.contrib.filters.admin import AutocompleteSelectFilter, RangeDateFilter

from .models import Article, Comment, Tag


class CommentInline(StackedInline):
    model = Comment
    show_count = True
    collapsible = True
    extra = 0
    autocomplete_fields = ('author',)


@admin.register(Article)
class ArticleAdmin(ModelAdmin):
    inlines = (CommentInline,)
    list_display = ('id', 'title', 'author', 'created_at', 'updated_at')
    list_filter = (
        ('author', AutocompleteSelectFilter),
        ('created_at', RangeDateFilter),
        ('updated_at', RangeDateFilter),
    )
    compressed_fields = True
    list_filter_sheet = False
    readonly_fields = ('created_at', 'updated_at')
    search_fields = ('title', 'id', 'slug')
    autocomplete_fields = ('author',)


@admin.register(Tag)
class TagAdmin(ModelAdmin):
    list_display = ('id', 'name', 'created_at', 'updated_at')
    list_filter = (
        ('created_at', RangeDateFilter),
        ('updated_at', RangeDateFilter),
    )
    compressed_fields = True
    list_filter_sheet = False
    readonly_fields = ('created_at', 'updated_at')
    search_fields = ('id', 'name')


@admin.register(Comment)
class CommentAdmin(ModelAdmin):
    list_display = ('id', 'body', 'article', 'author', 'created_at', 'updated_at')
    list_filter = (
        ('author', AutocompleteSelectFilter),
        ('created_at', RangeDateFilter),
        ('updated_at', RangeDateFilter),
    )
    compressed_fields = True
    list_filter_sheet = False
    readonly_fields = ('created_at', 'updated_at')
    autocomplete_fields = ('article', 'author')
