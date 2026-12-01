from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import JobApplication, SavedJob


def home(request):
    return render(request, 'home.html')


@login_required
def apply_job(request):

    if request.method == 'POST':

        job_title = request.POST.get('job_title')
        company = request.POST.get('company')
        location = request.POST.get('location')

        already_applied = JobApplication.objects.filter(
            user=request.user,
            job_title=job_title,
            company=company,
            location=location
        ).exists()

        if not already_applied:
            JobApplication.objects.create(
                user=request.user,
                job_title=job_title,
                company=company,
                location=location
            )

        return redirect('applications')

    return redirect('home')


# SAVE JOB VIEW
@login_required
def save_job(request):
    if request.method == 'POST':
        job_title = request.POST.get('job_title')
        company = request.POST.get('company')
        location = request.POST.get('location')

        saved_job, created = SavedJob.objects.get_or_create(
            user=request.user,
            job_title=job_title,
            company=company,
            location=location
        )

        if created:
            messages.success(request, 'Job saved successfully!')
        else:
            messages.info(request, 'This job is already saved!')

    return redirect('home')


# MY SAVED JOBS VIEW
@login_required
def saved_jobs(request):

    user_saved_jobs = SavedJob.objects.filter(
        user=request.user
    ).order_by('-saved_at')

    return render(request, 'saved_jobs.html', {
        'saved_jobs': user_saved_jobs
    })


# REMOVE SAVED JOB VIEW
@login_required
def remove_saved_job(request, saved_job_id):

    if request.method == 'POST':
        saved_job = SavedJob.objects.filter(
            id=saved_job_id,
            user=request.user
        ).first()

        if saved_job:
            saved_job.delete()

    return redirect('saved_jobs')

# MY APPLICATIONS VIEW
@login_required
def applications(request):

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

    return render(request, 'applications.html', {
        'applications': user_applications,
        'total_applications': total_applications,
        'pending_count': pending_count,
        'selected_count': selected_count,
        'rejected_count': rejected_count,
    })
