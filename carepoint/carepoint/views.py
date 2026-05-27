from django.shortcuts import render ,redirect
from .services import patient




def insert_success(request):
    return render(request, "success.html")


def insert_failed(request):
    return render(request, "failed.html")


def update_success(request):
    return render(request, "updatesuccess.html")


def update_failed(request):
    return render(request, "update_fail.html")


def insert_data(request):

    if request.method == "POST":

        patientID = request.POST.get("patientID")
        patient_name = request.POST.get("patient_name")
        age = request.POST.get("age")
        disease = request.POST.get("disease")
        doctor_name = request.POST.get("doctor_name")
        phone_number = request.POST.get("phone_number")

        obj = patient()

        data = obj.insert_record(patientID,patient_name,age,disease,doctor_name,phone_number)

        if data:
            return render(request, "success.html")

        else:
            return render(request, "failed.html")


def update_data(request):

    if request.method == "POST":

        patientID = request.POST.get("patientID")
        patient_name = request.POST.get("patient_name")
        age = request.POST.get("age")
        disease = request.POST.get("disease")
        doctor_name = request.POST.get("doctor_name")
        phone_number = request.POST.get("phone_number")

        obj = patient()

        data1 = obj.update_record(patientID, patient_name, age, disease, doctor_name, phone_number)

        if data1:
            return render(request, "updatesuccess.html")

        else:
            return render(request, "update_fail.html")

    return render(request, "update.html")


def delete_data(request):

    if request.method == "POST":

        patientID = request.POST.get("patientID")

        obj = patient()

        data = obj.delete_record(patientID)

        if data:
            return render(request, "deletesuccess.html")

        else:
            return render(request, "notdelete.html")


def display_data(request):

    obj = patient()

    data = obj.select_all()

    context = {
        "records": data
    }

    return render(request, "display.html", context)

def signup_page(request):
    return render(request,"signup.html")
def login_page(request):
    return render(request,"login.html")

def signup(request):
    if request.method=="POST":
        username=request.POST.get("name")
        email=request.POST.get("email")
        password=request.POST.get("password")
        obj= patient()

        data1=obj.signup_page(username,email,password)
        if data1:
            return render(request,"login.html")
        else:
            return render(request,"failed.html")


def login(request):
    if request.method=="POST":
        username=request.POST.get("email")
        password=request.POST.get("password")

        obj=patient()
        data=obj.login_user(username,password)
        if data:
            request.session["authenticated"]=True
            request.session["username"]=username
            request.session["data"] = data

    
            return redirect("dashboard_page")
        else:
            return render(request,"failed.html")
def dashboard_page(request):
    if not request.session.get("authenticated"):
        return redirect("login_page")
    data = request.session.get("data")
    return render(request,"dashboard.html",{"user":data})



def  logout(request):
    request.session["authenticated"]=False
    return render(request,"logout.html")
        
       