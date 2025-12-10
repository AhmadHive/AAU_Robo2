
from django.contrib.auth import login, authenticate
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Submission
from .forms import SubmissionForm
from .forms import CustomUserCreationForm, CustomAuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.exceptions import PermissionDenied

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = CustomAuthenticationForm()
    return render(request, 'login.html', {'form': form})


def home_view(request):
    return render(request, 'home.html', {'user': request.user})



def full_robot(request):
    return render (request,'full_robot.html')



def is_superuser(user):
    """تحقق إذا كان المستخدم مشرف"""
    return user.is_superuser

@login_required
def submit_project(request):
    """صفحة تسليم المشروع"""
    user = request.user
    
    # الحصول على track من المستخدم الحالي
    if hasattr(user, 'Track_chose'):
        user_track = user.Track_chose
    else:
        user_track = 'full_robot'
    
    # البحث عن تسليم سابق لهذا المستخدم في نفس المسار
    try:
        existing_submission = Submission.objects.get(
            team=user, 
            track=user_track
        )
    except Submission.DoesNotExist:
        existing_submission = None
    
    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        
        if form.is_valid():
            submission = form.save(commit=False)
            submission.team = user
            submission.track = user_track  # تعيين track من المستخدم الحالي
            submission.stage = 'stage1'  # تعيين قيمة افتراضية للمرحلت
            
            try:
                # البحث عن تسليم سابق لهذا المستخدم في نفس المسار
                existing = Submission.objects.get(
                    team=user, 
                    track=user_track
                )
                if existing.can_edit():
                    # تحديث التسليم الحالي
                    existing.title = submission.title
                    existing.description = submission.description
                    existing.drive_url = submission.drive_url
                    existing.drive_url2 = submission.drive_url2
                    existing.status = 'pending'
                    existing.save()
                    messages.success(request, 'تم تحديث التسليم بنجاح!')
                else:
                    messages.error(request, 'لا يمكن تعديل هذا التسليم بعد الآن')
                    return redirect('succses')
            except Submission.DoesNotExist:
            
                submission.save()
                messages.success(request, 'تم تسليم المشروع بنجاح!')
            
            return redirect('succses')
    else:
        form = SubmissionForm()
    
    context = {
        'form': form,
        'existing_submission': existing_submission,
        'user_track': user_track,
        'track_display': dict(Submission.TRACK_CHOICES).get(user_track, 'مسار الروبوت الكامل'),
    }
    return render(request, 'submission/submit.html', context)
@login_required
@user_passes_test(is_superuser)
def submission_list(request):
    """عرض جميع تسليمات الفرق - للمشرفين فقط"""
    submissions = Submission.objects.all().order_by('-submission_date')
    
    # احصائيات
    total_submissions = submissions.count()
    pending_count = submissions.filter(status='pending').count()
    accepted_count = submissions.filter(status='accepted').count()
    rejected_count = submissions.filter(status='rejected').count()
    needs_revision_count = submissions.filter(status='needs_revision').count()
    under_review_count = submissions.filter(status='under_review').count()  # تأكد من وجود هذا
    
    context = {
        'submissions': submissions,
        'total_submissions': total_submissions,
        'pending_count': pending_count,
        'accepted_count': accepted_count,
        'rejected_count': rejected_count,
        'needs_revision_count': needs_revision_count,
        'under_review_count': under_review_count, 
        'stage_choices': Submission.STAGE_CHOICES,
    }
    return render(request, 'submission/list.html', context)

@login_required
def my_submissions(request):
    """عرض تسليمات المستخدم فقط"""
    user = request.user
    submissions = Submission.objects.filter(team=user).order_by('-submission_date')
    
    submitted_stages = submissions.values_list('stage', flat=True)
    
    context = {
        'submissions': submissions,
        'submitted_stages': submitted_stages,
        'stage_choices': Submission.STAGE_CHOICES,
    }
    return render(request, 'submission/my_submissions.html', context)

@login_required
def submission_detail(request, pk):

    submission = get_object_or_404(Submission, pk=pk)
    
    
    if submission.team != request.user and not request.user.is_superuser:
        raise PermissionDenied("ليس لديك صلاحية للوصول إلى هذه الصفحة")
    
    context = {
        'submission': submission,
    }
    return render(request, 'submission/detail.html', context)

@login_required
def edit_submission(request, pk):
    """تعديل تسليم"""
    submission = get_object_or_404(Submission, pk=pk)
    
    
    if submission.team != request.user:
        raise PermissionDenied("ليس لديك صلاحية لتعديل هذا التسليم")
    
    if not submission.can_edit():
        messages.error(request, 'لا يمكن تعديل هذا التسليم بعد الآن')
        return redirect('submission_detail', pk=pk)
    
    if request.method == 'POST':
        form = SubmissionForm(request.POST, instance=submission)
        if form.is_valid():
            updated_submission = form.save(commit=False)
            updated_submission.status = 'pending'
            updated_submission.save()
            messages.success(request, 'تم تحديث التسليم بنجاح!')
            return redirect('submission_detail', pk=pk)
    else:
        form = SubmissionForm(instance=submission)
    
    context = {
        'form': form,
        'submission': submission,
        'is_edit': True,
    }
    return render(request, 'submission/submit.html', context)

@login_required
def delete_submission(request, pk):
    """حذف تسليم"""
    submission = get_object_or_404(Submission, pk=pk)
    
    if submission.team != request.user:
        raise PermissionDenied("ليس لديك صلاحية لحذف هذا التسليم")
    
    if not submission.can_edit():
        messages.error(request, 'لا يمكن حذف هذا التسليم بعد الآن')
        return redirect('submission_list')
    
    if request.method == 'POST':
        stage = submission.stage
        submission.delete()
        messages.success(request, f'تم حذف تسليم المرحلة {submission.get_stage_display()} بنجاح')
        return redirect('my_submissions')
    
    context = {
        'submission': submission,
    }
    return render(request, 'submission/delete.html', context)



def succesful(request):
    return render(request,'submission/sucsses.html')