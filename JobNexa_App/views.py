from django.urls import reverse
from urllib.parse import urlencode

from django.http import HttpResponse
from django.shortcuts import redirect,render, get_object_or_404
from .models import Customer, JobNotification, JobApplication, SavedJob
from django.db.models import Count

# Create your views here.
def index(request):
    return render(request,'JobNexa/index.html')
def open_signup(request):
    return render(request,'JobNexa/signup.html')

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        try:
            Customer.objects.get(username=username)
            return HttpResponse("Duplicate username")
        except:
            Customer.objects.create(
                username=username,
                password=password,
                email=email,
                phone=phone,
                address=address
            )
        return render(request,'JobNexa/signin.html')
    return HttpResponse("Invalid Request")

def open_signin(request):
    return render(request,'JobNexa/signin.html')


def signin(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            customer = Customer.objects.get(
                username=username,
                password=password
            )

            request.session['customer_id'] = customer.id

            if username.lower() == 'admin':
                request.session['role'] = 'admin'
                return redirect('admin_home')

            else:
                request.session['role'] = 'candidate'
                return redirect('jobseeker_home')
                
        except Customer.DoesNotExist:
            return HttpResponse("Invalid username or password")

    return HttpResponse("Invalid Request")


                
def signout(request):
    request.session.flush()
    return redirect('open_signin')

def open_add_job(request):
    company_name = request.GET.get('company', '')

    return render(
        request,
        'JobNexa/add_job.html',
        {'company_name': company_name}
    )


def add_job(request):

    if request.session.get('role') != 'admin':
        return redirect('open_signin')

    if request.method == 'POST':

        company_name = request.POST.get('company_name')

        JobNotification.objects.create(
            job_title=request.POST.get('job_title'),
            company_name=company_name,
            company_logo=request.FILES.get('company_logo'),
            company_url=request.POST.get('company_url'),
            job_description=request.POST.get('job_description'),
            job_role=request.POST.get('job_role'),
            required_skills=request.POST.get('required_skills'),
            experience_required=request.POST.get('experience_required'),
            job_location=request.POST.get('job_location'),
            employment_type=request.POST.get('employment_type'),
            salary_package=request.POST.get('salary_package'),
            number_of_openings=request.POST.get('number_of_openings'),
            application_deadline=request.POST.get('application_deadline') or None,
            apply_link=request.POST.get('apply_link'),
            job_status='Active'
        )

        query_string = urlencode({'company': company_name})

        return redirect(
            f"{reverse('manage_jobs')}?{query_string}"
        )

    company_name = request.GET.get('company', '')

    return render(
        request,
        'JobNexa/add_job.html',
        {'company_name': company_name}
    )


def apply_job(request, job_id):

    if request.session.get('role') not in ['admin', 'candidate']:
        return redirect('open_signin')

    if request.method == 'POST':

        applicant = get_object_or_404(
            Customer,
            id=request.session.get('customer_id')
        )

        job = get_object_or_404(
            JobNotification,
            id=job_id,
            job_status='Active'
        )

        application, created = JobApplication.objects.get_or_create(
            applicant=applicant,
            job=job
        )

        if created:
            return HttpResponse("Application submitted successfully!")

        return HttpResponse("You have already applied for this job.")

    return HttpResponse("Invalid Request")


def applicants(request, job_id):

    if request.session.get('role') != 'admin':
        return redirect('open_signin')

    job = get_object_or_404(JobNotification, id=job_id)

    applicant_list = JobApplication.objects.filter(
        job=job
    ).select_related('applicant').order_by('-applied_date')

    return render(
        request,
        'JobNexa/applicants.html',
        {
            'job': job,
            'applicant_list': applicant_list,
            'status_choices': JobApplication.STATUS_CHOICES
        }
    )



def update_application_status(request, application_id):

    if request.session.get('role') != 'admin':
        return redirect('open_signin')

    application = get_object_or_404(
        JobApplication,
        id=application_id
    )

    if request.method == 'POST':

        new_status = request.POST.get('application_status')

        valid_statuses = [
            choice[0]
            for choice in JobApplication.STATUS_CHOICES
        ]

        if new_status in valid_statuses:
            application.application_status = new_status
            application.save()

        return redirect(
            'applicants',
            job_id=application.job.id
        )

    return HttpResponse("Invalid Request")

            

def admin_home(request):

    if request.session.get('role') != 'admin':
        return redirect('open_signin')

    total_jobs = JobNotification.objects.count()

    active_jobs = JobNotification.objects.filter(
        job_status='Active'
    ).count()

    total_applicants = JobApplication.objects.count()

    pending_applications = JobApplication.objects.filter(
        application_status='Pending'
    ).count()

    context = {
        'total_jobs': total_jobs,
        'active_jobs': active_jobs,
        'total_applicants': total_applicants,
        'pending_applications': pending_applications,
    }

    return render(
        request,
        'JobNexa/admin_home.html',
        context
    )




def manage_jobs(request):

    search_company = request.GET.get('company', '').strip()

    jobs = JobNotification.objects.all().order_by(
        'company_name', '-posted_date'
    )

    if search_company:
        jobs = jobs.filter(
            company_name__icontains=search_company
        )

    companies = jobs.values_list(
        'company_name', flat=True
    ).distinct()

    company_groups = []

    for company in companies:

        company_jobs = jobs.filter(company_name=company)

        company_groups.append({
            'company_name': company,
            'jobs': company_jobs,
            'role_count': company_jobs.count()
        })

    return render(
        request,
        'JobNexa/manage_jobs.html',
        {
            'company_groups': company_groups,
            'search_company': search_company
        }
    )


                
def show_job(request):
    jobs = JobNotification.objects.all()
    return render(request,'JobNexa/show_job.html', {'jobList': jobs})


# ADMIN JOB DETAILS
def admin_job_details(request, job_id):

    # Only admin can access this page
    if request.session.get('role') != 'admin':
        return redirect('open_signin')

    job = get_object_or_404(
        JobNotification,
        id=job_id
    )

    return render(
        request,
        'JobNexa/admin_job_details.html',
        {
            'job': job
        }
    )


# JOBSEEKER JOB DETAILS
def jobseeker_job_details(request, job_id):

    # Only jobseeker can access this page
    if request.session.get('role') != 'candidate':
        return redirect('open_signin')

    applicant = get_object_or_404(
        Customer,
        id=request.session.get('customer_id')
    )

    job = get_object_or_404(
        JobNotification,
        id=job_id,
        job_status='Active'
    )

    already_applied = JobApplication.objects.filter(
        applicant=applicant,
        job=job
    ).exists()

    return render(
        request,
        'JobNexa/jobseeker_job_details.html',
        {
            'job': job,
            'username': applicant.username,
            'already_applied': already_applied
        }
    )


def open_update_job(request, job_id):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    try:
        job = JobNotification.objects.get(id=job_id)
        return render(request, 'JobNexa/update_job.html', {'job':job})
    except JobNotification.DoesNotExist:
        return HttpResponse("Job not found.")
      

def update_job(request, job_id):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')

    try:
        job = JobNotification.objects.get(id=job_id)

        if request.method == 'POST':
            job.job_title = request.POST.get('job_title')
            job.company_name = request.POST.get('company_name')
            job.company_url = request.POST.get('company_url') or ''
            job.job_description = request.POST.get('job_description')
            job.job_role = request.POST.get('job_role')
            job.required_skills = request.POST.get('required_skills')
            job.experience_required = request.POST.get('experience_required')
            job.job_location = request.POST.get('job_location')
            job.employment_type = request.POST.get('employment_type')
            job.salary_package = request.POST.get('salary_package')
            job.number_of_openings = request.POST.get('number_of_openings')
            job.application_deadline = request.POST.get('application_deadline') or None
            job.apply_link = request.POST.get('apply_link')

            if request.FILES.get('company_logo'):
                job.company_logo = request.FILES.get('company_logo')

            job.save()

            return redirect('show_job')

        return render(request, 'JobNexa/update_job.html', {'job': job})

    except JobNotification.DoesNotExist:
        return HttpResponse("Job not found.")


def delete_job(request, job_id):

    if request.session.get('role') != 'admin':
        return redirect('open_signin')

    job = get_object_or_404(
        JobNotification,
        id=job_id
    )

    if request.method == 'POST':
        job.delete()
        return redirect('manage_jobs')

    return redirect('manage_jobs')
            

def jobseeker_home(request):
    if request.session.get('role') != 'candidate':
        return redirect('open_signin')

    customer = get_object_or_404(
        Customer,
        id=request.session.get('customer_id')
    )

    jobs = JobNotification.objects.filter(job_status='Active').order_by('-posted_date')

    q = request.GET.get('q', '').strip()

    if q:
        from django.db.models import Q
        jobs = jobs.filter(
            Q(job_title__icontains=q) |
            Q(company_name__icontains=q)
        )

    return render(request, 'JobNexa/jobseeker_home.html', {
        'jobs': jobs,
        'username': customer.username
    })
    

def my_applications(request):

    if request.session.get('role') != 'candidate':
        return redirect('open_signin')

    applicant = get_object_or_404(
        Customer,
        id=request.session.get('customer_id')
    )

    applications = JobApplication.objects.filter(
        applicant=applicant
    ).select_related('job').order_by('-applied_date')

    return render(
        request,
        'JobNexa/my_applications.html',
        {'applications': applications}
    )
    
# SAVE JOB
def save_job(request, job_id):
    if request.session.get('role') != 'candidate':
        return redirect('open_signin')

    if request.method == 'POST':
        applicant = get_object_or_404(
            Customer,
            id=request.session.get('customer_id')
        )

        job = get_object_or_404(
            JobNotification,
            id=job_id,
            job_status='Active'
        )

        SavedJob.objects.get_or_create(
            applicant=applicant,
            job=job
        )

    return redirect('jobseeker_home')


# SAVED JOBS PAGE
def saved_jobs(request):
    if request.session.get('role') != 'candidate':
        return redirect('open_signin')

    applicant = get_object_or_404(
        Customer,
        id=request.session.get('customer_id')
    )

    saved_list = SavedJob.objects.filter(
        applicant=applicant
    ).select_related('job').order_by('-saved_date')

    return render(request, 'JobNexa/saved_jobs.html', {
        'saved_list': saved_list
    })

# REMOVE SAVED JOB
def remove_saved_job(request, saved_id):
    if request.session.get('role') != 'candidate':
        return redirect('open_signin')

    if request.method == 'POST':
        applicant = get_object_or_404(
            Customer,
            id=request.session.get('customer_id')
        )

        saved = get_object_or_404(
            SavedJob,
            id=saved_id,
            applicant=applicant
        )

        saved.delete()

    return redirect('saved_jobs')
