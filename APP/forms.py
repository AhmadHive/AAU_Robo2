from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser
from .models import Submission
from django.core.validators import URLValidator
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = [
            'username', 'password1', 'password2',
            'country','Track_chose', 'university', 'team_count',
            'supervisor_name', 'supervisor_email', 'supervisor_phone',
            'leader_name', 'leader_email', 'leader_phone',
            'member2_name', 'member2_email', 'member2_phone',
            'member3_name', 'member3_email', 'member3_phone',
            'member4_name', 'member4_email', 'member4_phone'
        ]
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].label = 'اسم الفريق'
        self.fields['username'].help_text = 'هذا هو اسم الفريق الذي ستستخدمه لتسجيل الدخول'
        

        self.fields['password1'].label = 'كلمة المرور'
        self.fields['password2'].label = 'تأكيد كلمة المرور'
        
        
        self.fields['member3_name'].required = False
        self.fields['member3_email'].required = False
        self.fields['member3_phone'].required = False
        self.fields['member4_name'].required = False
        self.fields['member4_email'].required = False
        self.fields['member4_phone'].required = False

class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.fields['username'].label = 'اسم الفريق'
        self.fields['password'].label = 'كلمة المرور'





class SubmissionForm(forms.ModelForm):
    
    drive_url = forms.URLField(
        label="رابط Drive للمشروع",
        widget=forms.URLInput(attrs={
            'class': 'form-control',
            'placeholder': 'https://drive.google.com/drive/folders/...',
            'dir': 'ltr'
        }),
        help_text="الرجاء وضع رابط مشروعك على Google Drive، تأكد من صلاحية الرابط"
    )
    
   
    
    class Meta:
        model = Submission
        
        fields = ['title', 'description', 'drive_url', 'drive_url2']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل عنوان المشروع',
                'dir': 'rtl'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'وصف المشروع وأهدافه وخطة العمل',
                'dir': 'rtl'
            }),
        }
        labels = {
            'title': 'عنوان المشروع',
            'description': 'وصف المشروع',
            'drive_url': 'رابط المشروع على Drive',
            'drive_url2': 'رابط إضافي',
        }
        help_texts = {
            'description': 'يجب أن يحتوي الوصف على الفكرة الرئيسية والأهداف وخطة العمل',
            'drive_url': 'تأكد من صلاحية رابط Drive وأنه يمكن للمحكمين الوصول إليه',
        }
    
    def clean_drive_url(self):
        url = self.cleaned_data.get('drive_url')
        if url:
            if 'drive.google.com' not in url:
                raise forms.ValidationError('الرجاء استخدام رابط Google Drive فقط')
            
            validator = URLValidator()
            try:
                validator(url)
            except:
                raise forms.ValidationError('الرجاء إدخال رابط صحيح')
        return url
    
    def clean_drive_url2(self):
        url = self.cleaned_data.get('drive_url2')
        if url:
            if 'drive.google.com' not in url:
                raise forms.ValidationError('الرجاء استخدام رابط Google Drive فقط')
            
            validator = URLValidator()
            try:
                validator(url)
            except:
                raise forms.ValidationError('الرجاء إدخال رابط صحيح')
        return url