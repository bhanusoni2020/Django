from django.http import HttpResponse, HttpResponseNotAllowed
from django.shortcuts import redirect, render

from .models import students

# Create your views here.

def blog_list(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()

        if not name or not email:
            return HttpResponse('Please provide both your name and email.', status=400)

        students.objects.create(name=name, email=email)
        return redirect('blog_list')

    return render(request, 'blog/base.html', {'students': students.objects.all()})


def delete_selected_students(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    student_ids = request.POST.getlist('student_ids')
    if not student_ids:
        return HttpResponse('Select at least one entry to delete.', status=400)

    students.objects.filter(pk__in=student_ids).delete()
    return redirect('blog_list')