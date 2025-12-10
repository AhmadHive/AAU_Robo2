from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.conf import settings
import os
from django.core.validators import URLValidator


class CustomUser(AbstractUser):

    Track=[
        ('full_robot','مسار الروبوت الكامل'),
        ('inovet','مسار الفكرة الابداعية'),
        ('pepar',"الورقة البحثية")
    ]

    ARAB_COUNTRIES = [
        ('SA', 'السعودية'),
        ('EG', 'مصر'),
        ('AE', 'الإمارات'),
        ('QA', 'قطر'),
        ('KW', 'الكويت'),
        ('BH', 'البحرين'),
        ('OM', 'عُمان'),
        ('JO', 'الأردن'),
        ('LB', 'لبنان'),
        ('SY', 'سوريا'),
        ('IQ', 'العراق'),
        ('PS', 'فلسطين'),
        ('YE', 'اليمن'),
        ('SD', 'السودان'),
        ('MA', 'المغرب'),
        ('DZ', 'الجزائر'),
        ('TN', 'تونس'),
        ('LY', 'ليبيا'),
        ('MR', 'موريتانيا'),
        ('SO', 'الصومال'),
        ('DJ', 'جيبوتي'),
        ('KM', 'جزر القمر'),
    ]
    
    
    country = models.CharField(max_length=20, choices=ARAB_COUNTRIES, verbose_name="الدولة")
    university = models.CharField(max_length=200, verbose_name="اسم الجامعة")
    team_count = models.IntegerField(
        verbose_name="عدد الفريق",
        validators=[MinValueValidator(2), MaxValueValidator(4)],
        default=2

    )
    Track_chose=models.CharField(choices=Track ,default='full_robot')
    
    supervisor_name = models.CharField(max_length=100, verbose_name="اسم المشرف")
    supervisor_email = models.EmailField(verbose_name="بريد المشرف")
    supervisor_phone = models.CharField(max_length=15, verbose_name="رقم هاتف المشرف", blank=True, null=True)
    
    
    leader_name = models.CharField(max_length=100, verbose_name="اسم قائد الفريق")
    leader_email = models.EmailField(verbose_name="بريد قائد الفريق")
    leader_phone = models.CharField(max_length=15, verbose_name="رقم هاتف قائد الفريق")
    
    
    member2_name = models.CharField(max_length=100, verbose_name="اسم العضو الثاني")
    member2_email = models.EmailField(verbose_name="بريد العضو الثاني")
    member2_phone = models.CharField(max_length=15, verbose_name="رقم هاتف العضو الثاني")
    
    
    member3_name = models.CharField(max_length=100, verbose_name="اسم العضو الثالث", blank=True, null=True)
    member3_email = models.EmailField(verbose_name="بريد العضو الثالث", blank=True, null=True)
    member3_phone = models.CharField(max_length=15, verbose_name="رقم هاتف العضو الثالث", blank=True, null=True)
    
    
    member4_name = models.CharField(max_length=100, verbose_name="اسم العضو الرابع", blank=True, null=True)
    member4_email = models.EmailField(verbose_name="بريد العضو الرابع", blank=True, null=True)
    member4_phone = models.CharField(max_length=15, verbose_name="رقم هاتف العضو الرابع", blank=True, null=True)
    
    def __str__(self):
        return f"{self.username} ({self.team_name_in_frontend()})"
    
    def team_name_in_frontend(self):
        """دالة لاستخدام username كاسم للفريق في الواجهة"""
        return self.username
    
    class Meta:
        verbose_name = "مستخدم"
        verbose_name_plural = "المستخدمين"





class Submission(models.Model):
    
    # استخدم نفس TRACK_CHOICES من CustomUser
    TRACK_CHOICES = [
        ('full_robot', 'مسار الروبوت الكامل'),
        ('inovet', 'مسار الفكرة الابداعية'),
        ('pepar', "الورقة البحثية")
    ]
    
    STATUS_CHOICES = [
        ('pending', 'قيد المراجعة'),
        ('under_review', 'قيد التقييم'),
        ('accepted', 'مقبول'),
        ('rejected', 'مرفوض'),
        ('needs_revision', 'يحتاج مراجعة'),
    ]
    
    STAGE_CHOICES = [
        ('stage1', 'المرحلة الأولى - الفكرة والمقترح'),
        ('stage2', 'المرحلة الثانية - النموذج الأولي'),
    ]
    
    team = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='submissions',
        verbose_name="الفريق"
    )
    
    # أضف حقل track هنا
    track = models.CharField(
        max_length=20,
        choices=TRACK_CHOICES,
        default='full_robot',
        verbose_name="مسار المشاركة"
    )
    
    stage = models.CharField(
        max_length=20,
        choices=STAGE_CHOICES,
        default='stage1',
        verbose_name="مرحلة التسليم"
    )
    
    title = models.CharField(
        max_length=200,
        verbose_name="عنوان المشروع"
    )
    
    description = models.TextField(
        verbose_name="وصف المشروع",
        help_text="وصف مختصر للمشروع وأهدافه"
    )

    drive_url = models.URLField(
        max_length=500,
        verbose_name="رابط Drive للمشروع",
        help_text="ضع رابط Google Drive للملفات الخاصة بالمشروع",
        validators=[URLValidator()]
    )
    
    drive_url2 = models.URLField(
        max_length=500,
        blank=True,
        null=True,
        verbose_name="رابط Drive إضافي",
        help_text="رابط إضافي للملفات (اختياري)"
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="حالة التسليم"
    )
    
   
    submission_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ التسليم"
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخر تحديث"
    )
    
    class Meta:
        verbose_name = "تسليم"
        verbose_name_plural = "التسليمات"
        ordering = ['-submission_date']
        unique_together = ['team', 'track']  
    
    def __str__(self):
        return f"{self.team.username} - {self.get_track_display()} - {self.status}"
    
    def can_edit(self):
        
        return self.status in ['pending', 'needs_revision']
    
    def get_drive_url_display(self):
        
        if self.drive_url:
            return self.drive_url[:50] + "..." if len(self.drive_url) > 50 else self.drive_url
        return ""