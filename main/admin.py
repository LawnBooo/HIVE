from django.contrib import admin
from django.utils.html import format_html
from .models import HoneyProduct

@admin.register(HoneyProduct)
class HoneyProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'weight', 'is_active', 'is_featured', 'image_preview']
    list_filter = ['is_active', 'is_featured', 'created_at']
    search_fields = ['title', 'short_description']
    list_editable = ['is_active', 'is_featured']

    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'short_description', 'detailed_description')
        }),
        ('Цена и вес', {
            'fields': ('price', 'weight')
        }),
        ('Изображение', {
            'fields': ('image', 'image_display')
        }),
        ('Статус', {
            'fields': ('is_active', 'is_featured')
        }),
    )

    readonly_fields = ['image_display']

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="60" height="60" style="object-fit: cover; border-radius: 8px;" />',
                obj.image.url
            )
        return "—"
    image_preview.short_description = 'Изображение'

    def image_display(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="200" style="object-fit: cover; border-radius: 12px; border: 2px solid #f0f0f0;" />',
                obj.image.url
            )
        return "Изображение не загружено"
    image_display.short_description = 'Предпросмотр'