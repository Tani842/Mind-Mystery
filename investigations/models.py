
from django.db import models


class Case(models.Model):

    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('difficult', 'Difficult'),
    ]

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    case_number = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=200)
    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default='easy'
    )

    location = models.CharField(max_length=200)
    incident_date = models.DateField()
    victim_name = models.CharField(max_length=150)
    victim_age = models.PositiveIntegerField()

    opening_story = models.TextField()
    case_description = models.TextField(blank=True)

    estimated_time = models.PositiveIntegerField(default=20)
    reward_coins = models.PositiveIntegerField(default=100)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.case_number} - {self.title}"


class Suspect(models.Model):

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name='suspects'
    )

    name = models.CharField(max_length=150)
    age = models.PositiveIntegerField()
    occupation = models.CharField(max_length=150)
    description = models.TextField()
    statement = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.name} - {self.case.title}"

    
class Evidence(models.Model):

    EVIDENCE_TYPES = [
        ('physical', 'Physical Evidence'),
        ('document', 'Document'),
        ('digital', 'Digital Evidence'),
        ('photograph', 'Photograph'),
    ]

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name='evidence_items'
    )

    title = models.CharField(max_length=200)
    evidence_type = models.CharField(
        max_length=20,
        choices=EVIDENCE_TYPES,
        default='physical'
    )

    description = models.TextField()
    image = models.ImageField(
        upload_to='case_evidence/',
        blank=True,
        null=True
    )

    is_hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
      ordering = ['id']

    def __str__(self):
        return f"{self.title} - {self.case.title}"


class WitnessStatement(models.Model):

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name='witness_statements'
    )

    suspect = models.ForeignKey(
        Suspect,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='witness_statements'
    )

    witness_name = models.CharField(max_length=150)
    statement = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
          ordering = ['id']

    def __str__(self):
        return f"{self.witness_name} - {self.case.title}"

    
class Riddle(models.Model):

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name='riddles'
    )

    stage_number = models.PositiveIntegerField()
    title = models.CharField(max_length=200)
    question = models.TextField()

    OPTION_CHOICES = [
        ('A', 'Option A'),
        ('B', 'Option B'),
        ('C', 'Option C'),
        ('D', 'Option D'),
    ]

    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)

    correct_answer = models.CharField(
        max_length=1,
        choices=OPTION_CHOICES
    )

    hint_1 = models.TextField()
    hint_2 = models.TextField(blank=True)

    hint_1_cost = models.PositiveIntegerField(default=5)
    hint_2_cost = models.PositiveIntegerField(default=10)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['stage_number']
        unique_together = ('case', 'stage_number')

    def __str__(self):
        return f"{self.case.case_number} - Stage {self.stage_number}: {self.title}"


