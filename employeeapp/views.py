from django.shortcuts import render, redirect
from .forms import EmployeeForm
from .models import Employee

# Create your views here.
#Create 
def add_employee(request):

    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'employee_form.html', {'form': form})

#read 
def employee_list(request):
    employees = Employee.objects.all()

    return render(request, 'employee_list.html', {'employees':employees})

#update
def edit_employee(request, id):
    employee = Employee.objects.get(id=id)

    if request.method =='POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employee_form.html', {'form':form})

def delete_employee(request,id):
    employee = Employee.objects.get(id=id)
    employee.delete()
    return redirect('employee_list')