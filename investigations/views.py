
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Case


def case_list(request):
    cases = Case.objects.filter(status='published').order_by('id')

    return render(request, 'investigations/case_list.html', {
        'cases': cases
    })


@login_required
def case_detail(request, case_id):
    case = get_object_or_404(
        Case,
        id=case_id,
        status='published'
    )

    return render(request, 'investigations/case_detail.html', {
        'case': case
    })
