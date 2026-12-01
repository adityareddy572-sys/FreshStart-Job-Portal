from .models import Profile
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect




# APPLICATIONS VIEW
@login_required
def applications(request):
    from jobs.models import JobApplication

    user_applications = JobApplication.objects.filter(
        user=request.user
    ).order_by('-applied_at')

    total_applications = user_applications.count()

    pending_count = user_applications.filter(
        status='Pending'
    ).count()

    selected_count = user_applications.filter(
        status='Selected'
    ).count()

    rejected_count = user_applications.filter(
        status='Rejected'
    ).count()

    context = {
        'applications': user_applications,
        'total_applications': total_applications,
        'pending_count': pending_count,
        'selected_count': selected_count,
        'rejected_count': rejected_count,
    }

    return render(request, 'applications.html', context)




# PROFILE VIEW
@login_required
def profile(request):

    user_profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        education = request.POST.get('education', '').strip()
        skills = request.POST.get('skills', '').strip()
        resume = request.FILES.get('resume')
        if phone and (
    len(phone) != 10
    or not phone.isdigit()
    or phone[0] not in '6789'
):
         return render(request, 'profile.html', {
        'user_profile': user_profile,
        'profile_completion': 0,
        'error': 'Please enter a valid 10-digit Indian mobile number.'
    })
        if resume and not resume.name.lower().endswith('.pdf'):
         return render(request, 'profile.html', {
        'user_profile': user_profile,
        'error': 'Please upload a PDF file only.'
    })

        request.user.first_name = full_name
        request.user.save()

        user_profile.phone = phone
        user_profile.education = education
        user_profile.skills = skills

        if resume:
            user_profile.resume = resume

        user_profile.save()
        return redirect('profile')

    profile_fields = [
        request.user.first_name,
        request.user.email,
        user_profile.phone,
        user_profile.education,
        user_profile.skills,
    ]

    completed_fields = sum(bool(field.strip()) for field in profile_fields)

    profile_completion = round(
        (completed_fields / len(profile_fields)) * 100
    )

    context = {
        'user_profile': user_profile,
        'profile_completion': profile_completion,
    }

    return render(request, 'profile.html', context)

# REMOVE RESUME VIEW
@login_required
def remove_resume(request):

    if request.method == 'POST':

        user_profile = Profile.objects.get(user=request.user)

        if user_profile.resume:
            user_profile.resume.delete(save=True)

    return redirect('profile')



# CANCEL APPLICATION VIEW
@login_required
def cancel_application(request, application_id):

    from jobs.models import JobApplication

    if request.method == 'POST':

        application = JobApplication.objects.filter(
            id=application_id,
            user=request.user
        ).first()

        if application:
            application.delete()

    return redirect('applications')


# LOGIN VIEW

def logout_view(request):
    logout(request)
    return redirect('login')
def login_view(request):

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        else:
            return render(request, 'login.html', {
                'error': 'Invalid email or password!'
            })

    return render(request, 'login.html')


# REGISTER VIEW
def register_view(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'register.html', {
                'error': 'Passwords do not match!'
            })

        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {
                'error': 'Email already registered!'
            })

        User.objects.create_user(
            username=email,
            email=email,
            first_name=full_name,
            password=password
        )

        return redirect('login')

    return render(request, 'register.html')


# DASHBOARD VIEW
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')



