from django.shortcuts import render,redirect
from app.models import *
from django.http import HttpResponse
# Create your views here.
def register(request):
     
     if request.method=='POST':
          sid=request.POST["sid"]
          sname=request.POST["sname"]
          sage=request.POST["sage"]
          semail=request.POST["semail"]
          course=request.POST["course"]
          if Student.objects.filter(sid=sid).exists():
                return HttpResponse('Student Id already exists')
          else:
               SO=Student(sid=sid,sname=sname,sage=sage,semail=semail,course=course)
               #he data stays in Python's memory. It is not stored in the database.
               SO.save()
               #now stored in database after so.save()
               #Django secretly generates SQL like this:INSERT INTO Student (sid, sname, sage, semail, course)VALUES (101, 'Jas', 22, 'jas@gmail.com', 'Python Full Stack');
               return render(request,'created_successfully.html')

          
         
     return render(request,'register.html')

def display_student_details(request):
    DSO=Student.objects.all()
    #it returns queryset[student(101),student(102)]> all students objects
    d={'DSO':DSO}
    return render(request,'display_student_details.html',d)

def delete_student(request,sid):
     #sid comes from url url 'delete_student'SO.sid %
     SO=Student.objects.get(sid=sid)
     SO.delete()
     DSO=Student.objects.all()
     #it returns queryset[student(101),student(102)]> all students objects
     d={'DSO':DSO}
     return render(request,'display_student_details.html',d)

def update_student(request,sid):
     if request.method=="POST":
                    sid=request.POST["sid"]
                    sname=request.POST["sname"]
                    sage=request.POST["sage"]
                    semail=request.POST["semail"]
                    course=request.POST["course"]
                    SO=Student.objects.get(sid=sid)
                    SO.sname=sname
                    SO.sage=sage
                    SO.semail=semail
                    SO.course=course
                    SO.save()
                    d=Student.objects.all()
                    return render(request,"display_Student_details.html",{"DSO":d})
     else:
          SO=Student.objects.get(sid=sid)        
          d={'sid':SO.sid,'sname':SO.sname,'sage':SO.sage,'semail':SO.semail,'course':SO.course}
          return render(request,'Update_Student.html',d)

def new_admin_login(request):
     if request.method=="POST":
           aname=request.POST["aname"]
           upass=request.POST["upass"]
           NAO=New_Admin(aname=aname,upass=upass)
           NAO.save()
           return redirect("admin_login")




     return render(request,'new_admin.html')#jas 123

def admin_login(request):
    if request.method == "POST":
        aname = request.POST.get("aname")
        upass = request.POST.get("upass")

        if New_Admin.objects.filter(aname=aname, upass=upass).exists():
            request.session["aname"] = aname
            return redirect("register")
        else:
            return HttpResponse("""
                <script>
                    alert("Invalid username or password");
                    window.location.href = "/admin_login/";
                </script>
            """)

    return render(request, "login.html")

def admin_logout(request):
    # Delete the currently logged-in admin
    aname = request.session.get("aname")

    if aname:
        New_Admin.objects.filter(aname=aname).delete()

    request.session.flush()

    return redirect("admin_login")