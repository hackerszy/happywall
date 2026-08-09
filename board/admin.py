from django.contrib import admin
from .models import Message, BannedWord


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status', 'created_at', 'likes_count')
    list_filter = ('status', 'created_at')
    search_fields = ('title', 'content', 'author__username')
    list_editable = ('status',)
    readonly_fields = ('created_at', 'likes_count')
    actions = ['approve_selected', 'reject_selected']

    @admin.display(description='点赞数')
    def likes_count(self, obj):
        return obj.likes_count

    @admin.action(description='批量通过审核')
    def approve_selected(self, request, queryset):
        queryset.update(status='approved', reject_reason='')

    @admin.action(description='批量拒绝（广告/辱骂/血腥）')
    def reject_selected(self, request, queryset):
        queryset.update(status='rejected', reject_reason='内容含违规信息')


@admin.register(BannedWord)
class BannedWordAdmin(admin.ModelAdmin):
    list_display = ('word', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('word',)
