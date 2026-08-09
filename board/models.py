from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Message(models.Model):
    """留言模型：用户分享一件让自己快乐的事"""
    STATUS_CHOICES = [
        ('pending', '待审核'),
        ('approved', '已通过'),
        ('rejected', '已拒绝'),
    ]

    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='作者')
    title = models.CharField('标题', max_length=100)
    content = models.TextField('内容', max_length=1000)
    image = models.ImageField('图片', upload_to='messages/', blank=True, null=True)
    status = models.CharField('状态', max_length=10, choices=STATUS_CHOICES, default='pending')
    reject_reason = models.CharField('拒绝原因', max_length=200, blank=True, default='')
    likes = models.ManyToManyField(User, related_name='liked_messages', blank=True)
    created_at = models.DateTimeField('发布时间', default=timezone.now)

    class Meta:
        ordering = ['-created_at']
        verbose_name = '留言'
        verbose_name_plural = '留言'

    def __str__(self):
        return f'{self.author.username}：{self.title}'

    @property
    def likes_count(self):
        return self.likes.count()


class BannedWord(models.Model):
    """敏感词库：用于过滤广告、辱骂、血腥等内容"""
    CATEGORY_CHOICES = [
        ('ad', '广告'),
        ('abuse', '辱骂'),
        ('violence', '血腥暴力'),
        ('other', '其他'),
    ]

    word = models.CharField('敏感词', max_length=50, unique=True)
    category = models.CharField('类别', max_length=10, choices=CATEGORY_CHOICES, default='other')
    created_at = models.DateTimeField('添加时间', default=timezone.now)

    class Meta:
        verbose_name = '敏感词'
        verbose_name_plural = '敏感词'

    def __str__(self):
        return self.word
