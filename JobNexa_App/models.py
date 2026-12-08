from django.db import models

# Create your models here.
class Customer(models.Model):
    username = models. CharField(max_length = 20)
    password = models.CharField(max_length = 20)
    email = models.CharField(max_length = 20)
    phone = models.CharField(max_length = 10)
    address = models.CharField(max_length = 50)


class JobNotification(models.Model):
    EMPLOYMENT_TYPES = (
        ('Full-Time', 'Full-Time'),
        ('Part-Time', 'Part-Time'),
        ('Internship', 'Internship'),
    )

    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Closed', 'Closed'),
    )

    # Company logo image upload
    company_logo = models.ImageField(
        upload_to='company_logos/',
        blank=True,
        null=True
    )

    # Company website URL
    company_url = models.URLField(
        max_length=500,
        blank=True,
        default=''
    )

    job_title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)
    job_description = models.TextField()
    job_role = models.CharField(max_length=150)
    required_skills = models.CharField(max_length=300)
    experience_required = models.CharField(max_length=100)
    job_location = models.CharField(max_length=150)

    employment_type = models.CharField(
        max_length=50,
        choices=EMPLOYMENT_TYPES,
        default='Full-Time'
    )

    salary_package = models.CharField(max_length=100)
    number_of_openings = models.PositiveIntegerField(default=1)
    application_deadline = models.DateField(null=True, blank=True)

    apply_link = models.URLField(max_length=500, blank=True, default='')

    posted_date = models.DateTimeField(auto_now_add=True)

    job_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Active'
    )

    posted_by = models.ForeignKey(
        Customer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posted_jobs'
    )


Job = JobNotification

class SavedJob(models.Model):
    applicant = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE
    )

    saved_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('applicant', 'job')

    def __str__(self):
        return self.applicant.username + " - " + self.job.job_title

class JobApplication(models.Model):

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Under Review', 'Under Review'),
        ('Shortlisted', 'Shortlisted'),
        ('Interview Scheduled', 'Interview Scheduled'),
        ('Selected', 'Selected'),
        ('Rejected', 'Rejected'),
    )

    applicant = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    applied_date = models.DateTimeField(auto_now_add=True)

    application_status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    class Meta:
        unique_together = ('applicant', 'job')
        
