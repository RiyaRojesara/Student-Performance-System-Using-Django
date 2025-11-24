from django.shortcuts import render , redirect , get_object_or_404
from django.http import HttpResponse
from .models import Student
from django.db.models import Count, Max, Min, Avg
from .forms import StudentForm


# Create your views here.
def HomePage(request):
    students = ["Riya", "Aarav", "Meera", "Kunal", "Sanya"]   # 5 names

    return render(request, 'students/home.html', {
        'student_list': students
    })


def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("students:list")
    else:
        form = StudentForm()

    return render(request, "students/add_student.html", {"form": form})


def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def top_students(request):
    students = Student.objects.filter(marks__gt=80)
    return render(request, 'students/list.html', {'students': students, 'title': 'Top Students'})

def failed_students(request):
    students = Student.objects.filter(marks__lt=35)
    return render(request, 'students/list.html', {'students': students, 'title': 'Failed Students'})

def starts_with_r(request):
    students = Student.objects.filter(name__startswith='R')
    return render(request, 'students/list.html', {'students': students, 'title': 'Names Starting With R'})

def ordered_students(request):
    students = Student.objects.order_by('-marks')
    return render(request, 'students/list.html', {'students': students, 'title': 'Ordered by Marks'})


def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect('students:list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/edit_student.html', {'form': form})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('students:list')

    return render(request, 'students/delete_confirm.html', {'student': student})

def summary(request):
    data = Student.objects.aggregate(
        total=Count('id'),
        highest=Max('marks'),
        lowest=Min('marks'),
        average=Avg('marks')
    )

    return render(request, 'students/summary.html', {'data': data})


def dashboard(request):
    total = Student.objects.count()
    avg_marks = Student.objects.aggregate(Avg('marks'))['marks__avg']

    top_students = Student.objects.order_by('-marks')[:3]
    low_scorers = Student.objects.filter(marks__lt=35)

    context = {
        "total": total,
        "avg": avg_marks,
        "top_students": top_students,
        "low_scorers": low_scorers,
    }
    
    return render(request, "students/dashboard.html", context)


def AboutPage(request):
    return render(request, "students/about.html")

def ContactPage(request):
    return render(request, "students/contact.html")