from django.db import models
from django.contrib.auth.models import User


class Project(models.Model):
    name            = models.CharField(max_length=100, verbose_name='نام پروژه')
    description     = models.TextField(verbose_name='توضیحات')
    created_at      = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    created_by      = models.ForeignKey(User, on_delete=models.CASCADE,
                                        related_name='projects', 
                                        verbose_name='ایجاد کننده' , 
                                        null=True , blank=True)

    class Meta:
        verbose_name = 'پروژه'
        verbose_name_plural = 'پروژه‌ها'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Task(models.Model):
    STATUS_CHOICES = [
        ('TODO', 'انجام نشده'),
        ('DOING', 'در حال انجام'),
        ('DONE', 'انجام شده'),
    ]
    PRIORITY_CHOICES = [
        ('LOW', 'کم'),
        ('MEDIUM', 'متوسط'),
        ('HIGH', 'زیاد'),
    ]

    name            = models.CharField(max_length=100, verbose_name='نام تسک')
    description     = models.TextField(verbose_name='توضیحات')
    status          = models.CharField(max_length=10, choices=STATUS_CHOICES, default='TODO', verbose_name='وضعیت')
    priority        = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM', verbose_name='اولویت')
    due_date        = models.DateField(null=True, blank=True, verbose_name='تاریخ سر رسید')
    created_at      = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at      = models.DateTimeField(auto_now=True, verbose_name='تاریخ به‌روزرسانی')
    project         = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks', verbose_name='پروژه')
    assigned_to     = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_tasks', verbose_name='شخص انجام دهنده')
    created_by      = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_tasks', verbose_name='ایجاد کننده')

    class Meta:
        verbose_name = 'تسک'
        verbose_name_plural = 'تسک‌ها'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Comment(models.Model):
    text            = models.TextField(verbose_name='متن نظر')
    created_at      = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    task            = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments', verbose_name='تسک')
    user            = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments', verbose_name='نویسنده')

    class Meta:
        verbose_name = 'نظر'
        verbose_name_plural = 'نظرات'
        ordering = ['-created_at']

    def __str__(self):
        return self.text[:50]
    
