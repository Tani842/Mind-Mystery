from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required(login_url='login')
def case_detail(request, case_id):

    return render(
        request,
        'investigations/case_detail.html'
    )