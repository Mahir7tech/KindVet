import razorpay
from django.conf import settings
from django.db.models import Avg
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import *
from django.utils import timezone
from datetime import datetime, timedelta, date
from django.core.mail import send_mail

# Create your views here.

################################ Main Index page View ##################################################################

def index_4(request):
    return render(request,'index-4.html')

########################################################################################################################



################################## Login And Register Views ############################################################

def register(request):
    return render(request,'register.html')

def registerdata(request):
    if request.method == "POST":
        name = request.POST.get("r_name")
        role = request.POST.get("r_role")
        email = request.POST.get("r_email")
        password = request.POST.get("r_pass")
        phone = request.POST.get("r_cont")
        img = request.FILES["r_idp"]

        if role == "user" :
            insertquery = Register(r_name=name, r_role=role, r_email=email, r_pass=password, r_cont=phone, r_idp=img,
                                   r_sta="approved")

        else:
            insertquery = Register(r_name=name, r_role=role, r_email=email, r_pass=password, r_cont=phone, r_idp=img,
                                   r_sta="unapproved")

        insertquery.save()
        messages.success(request, 'Registration successfully done')

        return redirect('/')
    return render(request, 'register.html')

def logindata(request):
    if request.method == "POST":
            email = request.POST.get("loginEmail")
            password = request.POST.get("loginPassword")

            try:
                user = Register.objects.get(
                    r_email=email,
                    r_pass=password,
                    r_sta="approved"
                )

                request.session["log_id"] = user.id
                request.session["log_name"] = user.r_name
                request.session["log_role"] = user.r_role

                return redirect("/index_4")

            except Register.DoesNotExist:
                messages.error(
                    request,
                    "Account not approved yet. Please wait for admin approval."
                )
                return redirect('/')
    return render(request, 'register.html')


def logout(request):
    try:
        del(request.session["log_id"])
        del (request.session["log_name"])
        del (request.session["log_email"])
        del (request.session["log_role"])
        return redirect("/")

    except:
        pass
        return render(request,'index-4.html')


def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('fp_email', '').strip()

        if not email:
            messages.error(request, 'Please enter your email address.')
            return redirect('forgot_password')

        try:
            user = Register.objects.get(r_email=email)

            send_mail(
                subject='KindVet - Your Account Password',
                message=f'''Hello {user.r_name},

                You requested your password for your KindVet account.

                Your Email   : {user.r_email}
                Your Password: {user.r_pass}

                Please login at: http://127.0.0.1:8000/

                - KindVet Team 🐾
                ''',
                from_email='kindvet@kindvet.com',
                recipient_list=[email],
                fail_silently=False,
            )
            messages.success(request, f'✅ Password sent to {email}! Check your terminal console.')

        except Register.DoesNotExist:
            messages.error(request, '❌ No account found with this email address.')

        except Exception as e:
            messages.error(request, f'❌ Error: {str(e)}')

        return redirect('forgot_password')

    return render(request, 'Forgotpassword.html')

########################################################################################################################



####################################### Doctor Profile Data View #######################################################

def doctorprofile(request):
    doc_id = request.session["log_id"]
    allreglogs = Register.objects.filter(id=doc_id)
    locations = Location.objects.all()
    context = {
        "logreg":allreglogs,
        "locations":locations,
    }
    return render(request,'doctorprofile.html',context)

def docprodata(request):
    if request.method == "POST":
        doc_id = request.session["log_id"]

        dname = request.POST.get("user")
        dtype = request.POST.get("type")
        dimgs = request.FILES.get("image")
        dstat = request.POST.get("starting_time")
        dend = request.POST.get("ending_time")
        dadd = request.POST.get("address")
        dloc = request.POST.get("location")
        ddesc = request.POST.get("description")
        dfee = request.POST.get("fee")

        doctor_obj = Register.objects.get(id=doc_id)
        location_obj = Location.objects.get(id=dloc)

        insertquerys = DoctorProfile(
            d_name=doctor_obj,
            d_type=dtype,
            d_img=dimgs,
            d_s_time=dstat,
            d_e_time=dend,
            d_add=dadd,
            d_loc=location_obj,
            d_desc=ddesc,
            d_fee=dfee
        )

        insertquerys.save()
        messages.success(request, 'Profile Created Successfully')

        return redirect(index_4)

    return render(request, 'doctorprofile.html')

########################################################################################################################



#################################### Notes Create & Seen View ##########################################################

def notes(request):
    notes_id = request.session["log_id"]
    notelog = Register.objects.filter(id=notes_id)

    context = {
        "notelog":notelog,
    }

    return render(request,'notes.html',context)

def notedata(request):
    if request.method == "POST":
        notes_id = request.session["log_id"]
        uname = request.POST.get("name")
        nimage = request.FILES["Image"]
        utitle = request.POST.get("Title")
        unote = request.POST.get("Notes")

        notes_obj = Register.objects.get(id=notes_id)

        insertquerys = Healthcare(h_d_id=notes_obj,
                                   h_img=nimage,
                                   h_title=utitle,
                                   h_note=unote)

        insertquerys.save()
        messages.success(request, 'Notes Created Successfully')

        return redirect(notes)

    return render(request,'notes.html')



def Notesread(request):
    noteread = Healthcare.objects.all().order_by('-h_crea')

    context = {
        "noteread":noteread,
    }
    return render(request,'notesreading.html',context)

########################################################################################################################




######################################## User Profile Data View#########################################################

def userprofile(request):
    user_id = request.session["log_id"]
    userreglogs = Register.objects.filter(id=user_id)

    context = {
            "ulogreg": userreglogs,
    }

    return render(request,'userprofile.html',context)


def userprodata(request):
    if request.method == "POST":
        user_id = request.session["log_id"]
        uname = request.POST.get("user")
        uadrs = request.POST.get("address")
        udob = request.POST.get("date_of_birth")
        upro = request.POST.get("profession")
        ubio = request.POST.get("bio")
        uimage = request.FILES["userprofile_image"]

        user_obj = Register.objects.get(id=user_id)

        insertquerys =UserProfile(u_name=user_obj,
                                  u_add=uadrs,
                                  u_dob=udob,
                                  u_pro=upro,
                                  u_bio=ubio,
                                  u_img=uimage)

        insertquerys.save()
        messages.success(request, 'Profile Created Successfully')

        return redirect(index_4)

    return render(request,'userprofile.html')

########################################################################################################################



################################### Show User Profile View #############################################################

def showuser(request):
    user_id = request.session.get("log_id")

    if not user_id:
        return redirect("/login")

    user_data = Register.objects.get(id=user_id)
    profile = UserProfile.objects.filter(u_name=user_data).first()
    user_pets = Pet.objects.filter(p_user=user_data)

    from datetime import date
    alarms = CheckupAlarm.objects.filter(c_user=user_data).order_by('-c_date', '-c_time')

    today = date.today()
    for alarm in alarms:
        if alarm.c_stat == 'pending' and alarm.c_date < today:
            alarm.c_stat = 'missed'
            alarm.save()

    # USER APPOINTMENTS
    appointments = Appointment.objects.filter(
        a_user=user_data
    ).select_related('a_sch', 'a_sch__s_dct_id').order_by('-a_sch__s_date', '-slot_start')

    context = {
        "user_data"    : user_data,
        "profile"      : profile,
        "user_pets"    : user_pets,
        "alarms"       : alarms,
        "appointments" : appointments,
    }

    return render(request, "showuser.html", context)

########################################################################################################################



################################## Show Doctor Profile View ############################################################

def showdoctor(request):
    user_id = request.session.get("log_id")

    if not user_id:
        return redirect("/login")

    dp_data = Register.objects.get(id=user_id)
    dprofile = DoctorProfile.objects.filter(d_name=dp_data).first()
    d_schedule = Schedule.objects.filter(s_dct_id=dp_data)
    feedbacks = Feedback.objects.filter(f_doc__a_sch__s_dct_id=dp_data).order_by('-f_cre')

    context = {
        "dp_data": dp_data,
        "dprofile": dprofile,
        "d_schedule": d_schedule,
        "feedbacks": feedbacks,
    }


    return render(request, 'showdoctor.html', context)

########################################################################################################################



####################################### Pet Data View ##################################################################

def pet(request):
    owner_id = request.session["log_id"]
    ownerreglogs = Register.objects.filter(id=owner_id)

    context = {
        "ownerlogreg": ownerreglogs,
    }

    return render(request,'pet.html',context)

def petdata(request):
    if request.method == "POST":
        owner_id = request.session["log_id"]
        pname = request.POST.get("name")
        ptyp = request.POST.get("type")
        pgender = request.POST.get("gen")
        pwei = request.POST.get("weight")
        pstat = request.POST.get("status")
        pimage = request.FILES["img"]

        owner_obj = Register.objects.get(id=owner_id)

        insertquerys = Pet(p_user=owner_obj,
                           p_name=pname,
                           p_type=ptyp,
                           p_gen=pgender,
                           p_weight=pwei,
                           p_status = pstat,
                           p_img=pimage)

        insertquerys.save()
        messages.success(request, 'Profile Created Successfully')

        return redirect(index_4)

    return render(request,'pet.html')

########################################################################################################################



###################### Doctor Schedule Data View #######################################################################

def schedule(request):
    sch_id = request.session["log_id"]
    schreglogs = Register.objects.filter(id=sch_id)

    context = {
        "schreglog":schreglogs,
    }

    return render(request,'schedule.html',context)

def schdata(request):
    if request.method == "POST":
        sch_id = request.session["log_id"]

        sname = request.POST.get("name")
        sday = request.POST.get("day")
        sdate = request.POST.get("date")
        sstime = request.POST.get("start_time")
        sdtime = request.POST.get("end_time")
        sstatus = request.POST.get("status")

        schedule_obj = Register.objects.get(id=sch_id)

        insertquerys = Schedule(s_dct_id=schedule_obj,
                                s_day=sday,
                                  s_date=sdate,
                                  s_s_time=sstime,
                                  s_e_time=sdtime,
                                  s_stat=sstatus)

        insertquerys.save()
        messages.success(request, 'Schedule Created Successfully')


        return redirect(index_4)
    return render(request, 'schedule.html')

########################################################################################################################



########################## Doctor Appointment , Appointment , Payment View #############################################

def docappoint(request):

    now = timezone.localtime()   # current date & time

    schedules = Schedule.objects.filter(
        s_date__gte = now.date()
    ).select_related('s_dct_id')

    # Extra filtering → jo aaje ni date hoy to end time pan check karvu
    valid_schedules = []

    for s in schedules:
        if s.s_date == now.date():
            if s.s_e_time > now.time():
                valid_schedules.append(s)
        else:
            valid_schedules.append(s)

    doctor_profiles = DoctorProfile.objects.filter(
        d_name__in = [s.s_dct_id.id for s in valid_schedules]
    ).distinct()

    for doc in doctor_profiles:
        avg = Feedback.objects.filter(
            f_doc__a_sch__s_dct_id=doc.d_name
        ).aggregate(Avg('f_rat'))

        doc.avg_rating = avg['f_rat__avg'] or 0

    context = {
        "docapp": doctor_profiles,
        "schedules": valid_schedules
    }

    return render(request,'doctorappointment.html',context)


def appointment(request, id):
    user_id = request.session.get("log_id")

    if not user_id:
        messages.error(request, "Please login first")
        return redirect("/")

    user = Register.objects.get(id=user_id)
    doctor_reg = get_object_or_404(Register, id=id)

    # Doctor Profile Check
    try:
        doc_profile = DoctorProfile.objects.get(d_name=doctor_reg)
        fee_amount = doc_profile.d_fee

    except DoctorProfile.DoesNotExist:
        messages.error(request, "Doctor profile not completed yet.")
        return redirect("docappoint")

    now = timezone.localtime()
    schedules = Schedule.objects.filter(s_dct_id=doctor_reg, s_stat="available", s_date__gte=now.date())

    slot_list = []
    for s in schedules:
        start_dt = timezone.make_aware(datetime.combine(s.s_date, s.s_s_time))
        end_dt = timezone.make_aware(datetime.combine(s.s_date, s.s_e_time))

        while start_dt < end_dt:
            next_dt = start_dt + timedelta(hours=1)
            if start_dt <= now:
                start_dt = next_dt
                continue
            is_booked = Appointment.objects.filter(a_sch=s, slot_start=start_dt.time(),
                                                   slot_end=next_dt.time()).exists()
            if not is_booked:
                slot_list.append({
                    "schedule_id": s.id, "slot_start": start_dt.strftime("%H:%M"),
                    "slot_end": next_dt.strftime("%H:%M"),
                    "show": start_dt.strftime("%I:%M %p") + " - " + next_dt.strftime("%I:%M %p"),
                    "date": s.s_date
                })
            start_dt = next_dt

    if request.method == "POST":
        slot_data = request.POST.get("slot_data")
        payment_mode = request.POST.get("p_mtd")

        if not slot_data:
            messages.error(request, "Please select a time slot.")
            return redirect(request.path)

        sch_id, s_start, s_end = slot_data.split("|")
        sch_obj = Schedule.objects.get(id=sch_id)

        new_app = Appointment.objects.create(
            a_user=user, a_sch=sch_obj, a_check=request.POST.get("a_check"),
            slot_start=s_start, slot_end=s_end, a_sta="pending"
        )

        if payment_mode == "online":
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_SECRET_KEY))

            razorpay_order = client.order.create({
                "amount": int(float(fee_amount) * 100),
                "currency": "INR",
                "payment_capture": "1"
            })
            Payment.objects.create(
                p_app=new_app, p_user=user, p_amt=fee_amount, p_mtd="Online",
                p_stt="paid", p_r_o_id=razorpay_order['id'], p_add=doc_profile.d_add
            )
            return render(request, "payment.html", {
                "razorpay_order_id": razorpay_order['id'], "amount": int(float(fee_amount) * 100),
                "key": settings.RAZORPAY_KEY_ID, "user": user
            })
        else:
            Payment.objects.create(p_app=new_app, p_user=user, p_amt=fee_amount, p_mtd="Cash", p_stt="pending",
                                   p_add=doc_profile.d_add)
            messages.success(request, "Appointment Booked! Pay at Clinic.")
            return redirect("/index_4")


    return render(request, 'appointment.html',
                  {"user": user, "doctor": doctor_reg, "slots": slot_list, "fee": fee_amount})


def payment_success(request):
    order_id = request.GET.get('order_id')

    data = request.session.get('appointment_data')

    if order_id and data:
        user = Register.objects.get(id=request.session.get("log_id"))
        sch_obj = Schedule.objects.get(id=data['sch_id'])

        # CREATE Appointment NOW
        app_obj = Appointment.objects.create(
            a_user=user,
            a_sch=sch_obj,
            a_check=data['a_check'],
            slot_start=data['slot_start'],
            slot_end=data['slot_end'],
            a_sta='confirmed'
        )

        # CREATE Payment NOW
        Payment.objects.create(
            p_app=app_obj,
            p_user=user,
            p_amt=sch_obj.s_dct_id.doctorprofile.d_fee,
            p_mtd="Online",
            p_stt="paid",
            p_r_o_id=order_id,
            p_add=sch_obj.s_dct_id.doctorprofile.d_add
        )

        messages.success(request, "Payment Success! Appointment Confirmed.")

        del request.session['appointment_data']

    return redirect("/index_4")

def payment(request):
    return render(request,'payment.html')

########################################################################################################################


############################### View Appointments View [Doctor Side] ###################################################

def doctor_appointments(request):
    doc_id = request.session.get("log_id")
    if not doc_id:
        return redirect("/")

    appointments = Appointment.objects.filter(
        a_sch__s_dct_id__id=doc_id
    ).select_related('a_user', 'a_sch').order_by('-a_cre')

    for app in appointments:
        app.user_pets = Pet.objects.filter(p_user=app.a_user)
        # UserProfile fetch karo
        try:
            app.user_profile = UserProfile.objects.get(u_name=app.a_user)
        except UserProfile.DoesNotExist:
            app.user_profile = None

    return render(request, 'viewappointment.html', {'appointments': appointments})

def mark_as_completed(request, app_id):
    try:
        appointment = Appointment.objects.get(id=app_id)
        appointment.a_sta = 'completed'
        appointment.save()
        messages.success(request, "Appointment status updated to Completed!")
    except Appointment.DoesNotExist:
        messages.error(request, "Appointment not found!")

    return redirect('/doctor_appointments')

########################################################################################################################



########################################## Alarm Page View #############################################################

def add_alarm(request):
    if not request.session.get('log_id') or request.session.get('log_role') != 'doctor':
        return redirect('/')

    pets  = Pet.objects.all()
    users = Register.objects.filter(r_role='user')

    if request.method == 'POST':
        pet  = get_object_or_404(Pet,id=request.POST.get('c_pet'))
        user = get_object_or_404(Register,id=request.POST.get('c_user'))

        CheckupAlarm.objects.create(
            c_pet  = pet,
            c_user = user,
            c_chk  = request.POST.get('c_chk'),
            c_date = request.POST.get('c_date'),
            c_time = request.POST.get('c_time'),
            c_stat = 'pending',
        )
        messages.success(request, 'Checkup Alarm set successfully!')
        return redirect('alarm_manage')

    return render(request, 'checkup_alarm.html', {
        'pets'  : pets,
        'users' : users,
        'today' : date.today(),
        'mode'  : 'add',
        'alarms': CheckupAlarm.objects.all().order_by('-c_date', '-c_time'),
    })


def alarm_manage(request):
    if not request.session.get('log_id') or request.session.get('log_role') != 'doctor':
        return redirect('/')

    today  = date.today()
    alarms = CheckupAlarm.objects.all().order_by('-c_date', '-c_time')

    # Auto-mark missed
    for alarm in alarms:
        if alarm.c_stat == 'pending' and alarm.c_date < today:
            alarm.c_stat = 'missed'
            alarm.save()

    return render(request, 'checkup_alarm.html', {
        'alarms': alarms,
        'pets'  : Pet.objects.all(),
        'users' : Register.objects.filter(r_role='user'),
        'today' : today,
        'mode'  : 'add',
    })


def alarm_status(request, alarm_id, new_status):
    """One view handles Done / Cancel — called via POST button."""
    if not request.session.get('log_id') or request.session.get('log_role') != 'doctor':
        return redirect('/')

    alarm = get_object_or_404(CheckupAlarm, id=alarm_id)

    allowed = ['done', 'cancelled', 'active', 'pending']
    if new_status in allowed:
        alarm.c_stat = new_status
        alarm.save()
        messages.success(request, f'Alarm marked as {new_status.upper()}!')

    return redirect('alarm_manage')


def delete_alarm(request, alarm_id):
    if not request.session.get('log_id') or request.session.get('log_role') != 'doctor':
        return redirect('/')

    alarm = get_object_or_404(CheckupAlarm, id=alarm_id)
    alarm.delete()
    messages.success(request, 'Alarm deleted!')
    return redirect('alarm_manage')

########################################################################################################################



###################################### Feedback Data View ##############################################################

def feedback(request):
    user_id = request.session.get("log_id")
    if not user_id:
        return redirect("/")

    submitted_ids = Feedback.objects.filter(f_user_id=user_id).values_list('f_doc_id', flat=True)

    appointments = Appointment.objects.filter(
        a_user_id=user_id,
        a_sta='completed'
    ).exclude(id__in=submitted_ids).select_related('a_sch__s_dct_id')

    context = {
        "appointments": appointments,
    }
    return render(request, 'feedback.html', context)


def feedbackdata(request):
    if request.method == "POST":
        user_id = request.session.get("log_id")
        app_id = request.POST.get("f_doc")
        rating = request.POST.get("rat")
        comment = request.POST.get("com")

        if not app_id:
            messages.error(request, "Please select an appointment.")
            return redirect('/feedback')

        if Feedback.objects.filter(f_user_id=user_id, f_doc_id=app_id).exists():
            messages.warning(request, "Feedback already submitted!")
            return redirect('/feedback')

        user_obj = Register.objects.get(id=user_id)
        app_obj = Appointment.objects.get(id=app_id)

        # Data Save
        Feedback.objects.create(
            f_user=user_obj,
            f_doc=app_obj,
            f_com=comment,
            f_rat=rating
        )

        messages.success(request, "Thank you for your feedback!")
        return redirect('/index_4')

    return redirect('/feedback')

########################################################################################################################



############################################## Contact Data View #######################################################

def contact(request):
    return render(request,'contact.html')

def contdetails(request):
    if request.method == "POST":
        coname = request.POST.get("name")
        coemail = request.POST.get("email")
        cosubject = request.POST.get("subject")
        comessage = request.POST.get("message")

        insertquerys = ContactDetails(c_name=coname,
                                      c_email=coemail,
                                      c_sub=cosubject,
                                      c_mes=comessage)

        insertquerys.save()
        messages.success(request, 'Message sent ')

        return redirect('/contact')
    return render(request, 'contact.html')


########################################################################################################################



################# Term & Conditions , Privacy Policy , About , Error , FAQ  Page Views #################################

def term_condition(request):
    return render(request,'term&condition.html')

def privacy(request):
    return render(request,'privacypolicy.html')

def about(request):
    return render(request,'about.html')

def error(request):
    return render(request,'error.html')

def faq(request):
    return render(request,'faq.html')

########################################################################################################################