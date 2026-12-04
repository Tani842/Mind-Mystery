from django.shortcuts import render
from investigations.models import Case


def home(request):
    cases = Case.objects.filter(status='published').order_by('id')

    print("PUBLISHED CASES:", cases.count())

    return render(request, 'core/home.html', {
        'cases': cases
    })