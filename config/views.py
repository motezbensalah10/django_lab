from django.shortcuts import render
def home(request):
 return render(request, 'home.html')
def about(request):
 return render(request, 'about.html')
def contact(request):
 return render(request, 'contact.html')
def students(request):
 students_list = [
 {"name": "Ahmed", "age": 20, "specialty": "Computer Science"},
 {"name": "Sara", "age": 21, "specialty": "Networking"},
 {"name": "Yasmine", "age": 22, "specialty": "Software Engineering"}
 ]
 return render(request, 'students.html', {
 'students': students_list
 })

def teachers(request):
 teachers_list = [
 {"name": "Mr.Ali", "department": "computer science", "experience": "5 years"},
 {"name": "Ms.Salma", "department": "networking", "experience": "10 years"},
 {"name": "Mr. Karim", "department": "software engineering", "experience": "3 years"}
 ]
 return render(request, 'teachers.html', {
 'teachers': teachers_list
 })
