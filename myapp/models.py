from django.db import models
from django.utils.safestring import mark_safe


# Create your models here. mahir 123


#***********************************STATE*****************************************#

class State(models.Model):
    state_name = models.CharField(max_length=20,verbose_name='STATE NAME')

    def __str__(self):
        return self.state_name





#***********************************CITY******************************************#

class City(models.Model):
    c_name = models.CharField(max_length=20,verbose_name='CITY NAME')
    state = models.ForeignKey(State,on_delete=models.CASCADE,verbose_name='STATE NAME')

    def __str__(self):
        return self.c_name





#***********************************LOCATION*****************************************#

class Location(models.Model):
    l_add = models.TextField(verbose_name='ADDRESS')
    l_city = models.ForeignKey(City,on_delete=models.CASCADE,verbose_name='CITY')
    l_stat = models.ForeignKey(State,on_delete=models.CASCADE,verbose_name='STATE')
    l_pin = models.CharField(max_length=6,verbose_name='PINCODE')

    def __str__(self):
        return self.l_add





#***********************************Register*****************************************#

class Register(models.Model):
    role = [
        ('user','USER'),
        ('doctor','DOCTOR'),
    ]
    Stat = [
        ('approved', 'APPROVED'),
        ('unapproved', 'UNAPPROVED'),
    ]
    r_name = models.CharField(max_length=50,verbose_name='NAME')
    r_role = models.CharField(max_length=15,verbose_name='ROLE',choices=role)
    r_email = models.EmailField(verbose_name='E-MAIL')
    r_pass = models.CharField(max_length=128,verbose_name='PASSWORD')
    r_cont = models.CharField(max_length=10,verbose_name='CONTACT')
    r_idp = models.ImageField(verbose_name='ID PROOF')
    r_sta = models.CharField(max_length=15,verbose_name='STATUS',choices=Stat)

    def __str__(self):
        return self.r_name

    def r_image(self):
        return mark_safe('<img src = "{}" width="100" />' .format(self.r_idp.url))






#***********************************DOCTOR PROFILE****************************************#

class DoctorProfile(models.Model):
    d_name = models.ForeignKey(Register,on_delete=models.CASCADE,verbose_name='DOCTOR NAME')
    d_type = models.TextField(verbose_name='TYPE')
    d_img = models.ImageField(verbose_name='DOCTORPROFILE IMAGE')
    d_s_time = models.TimeField(verbose_name='OPEN TIME')
    d_e_time = models.TimeField(verbose_name='CLOSE TIME')
    d_add = models.TextField(verbose_name='ADDRESS')
    d_loc = models.ForeignKey(Location,on_delete=models.CASCADE,verbose_name='LOCATION')
    d_desc = models.TextField(verbose_name='DESCRIPTION')
    d_fee = models.FloatField(verbose_name='FEE')


    def d_image(self):
        return mark_safe('<img src = "{}" width="100" />' .format(self.d_img.url))






#***********************************USER PROFILE****************************************#
class UserProfile(models.Model):
    u_name = models.ForeignKey(Register,on_delete=models.CASCADE,verbose_name='USER NAME')
    u_add = models.TextField(verbose_name='ADDRESS')
    u_dob = models.DateField(verbose_name='DATE OF BIRTH')
    u_pro = models.CharField(verbose_name='PROFESSION')
    u_bio = models.TextField(verbose_name='BIO')
    u_img = models.ImageField(verbose_name='USERPROFILE IMAGE')


    def u_image(self):
        return mark_safe('<img src = "{}" width="100" />' .format(self.u_img.url))







#***********************************CONTACT DETAILS*****************************************#
class ContactDetails(models.Model):
    c_name = models.CharField(max_length=50,verbose_name='CONTACT NAME')
    c_email = models.EmailField(verbose_name='E-MAIL')
    c_sub = models.CharField(max_length=50,verbose_name='SUBJECT')
    c_mes = models.TextField(verbose_name='MESSAGE')
    c_tp = models.DateTimeField(auto_now_add=True,verbose_name='TIME')

    def __str__(self):
        return self.c_name







#***********************************Healthcare Notes*****************************************#

class Healthcare(models.Model):
    h_d_id = models.ForeignKey(Register,on_delete=models.CASCADE,verbose_name='DOCTOR')
    h_img = models.ImageField(verbose_name='IMAGE')
    h_title = models.CharField(max_length=100,verbose_name='TITLE')
    h_note = models.CharField(max_length=256,verbose_name='NOTES')
    h_crea = models.DateTimeField(auto_now_add=True,verbose_name='Create AT')

    def __str__(self):
        return self.h_title

    def hc_image(self):
        return mark_safe('<img src = "{}" width="100" />'.format(self.h_img.url))








#***********************************PET*****************************************#

class Pet(models.Model):
    gen = [
        ('MALE', 'MALE'),
        ('FEMALE', 'FEMALE'),
    ]
    p_user = models.ForeignKey(Register,on_delete=models.CASCADE,verbose_name='USER NAME')
    p_name = models.CharField(max_length=20,verbose_name='PET NAME')
    p_img = models.ImageField(verbose_name='Image')
    p_type = models.CharField(max_length=15,verbose_name='TYPE')
    p_gen = models.CharField(max_length=15,verbose_name='GENDER',choices=gen)
    p_weight = models.FloatField(verbose_name='WEIGHT')
    p_status = models.CharField(max_length=30,verbose_name='STATUS')

    def __str__(self):
        return self.p_name

    def pet_img(self):
        return mark_safe('<img src = "{}" width="100" />' .format(self.p_img.url))





#***********************************SCHEDULE*****************************************#

class Schedule(models.Model):
    status = [
        ('available','AVAILABLE'),
        ('not available', 'NOT AVAILABLE')
    ]

    s_dct_id = models.ForeignKey(Register,on_delete=models.CASCADE,verbose_name='DOCTOR')
    s_day = models.CharField(max_length=20,verbose_name='DAY')
    s_date = models.DateField(verbose_name='DATE')
    s_s_time = models.TimeField(verbose_name='START TIME')
    s_e_time = models.TimeField(verbose_name='END TIME')
    s_stat = models.CharField(max_length=20,verbose_name='STATUS',choices=status)
    s_cre = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.s_day



#***********************************APPOINTMENT*****************************************#

class Appointment(models.Model):
    asts = [
        ('pending','PENDING'),
        ('completed', 'COMPLETED'),
        ('cancelled', 'CANCELLED'),
    ]

    a_user = models.ForeignKey(Register,on_delete=models.CASCADE,verbose_name='USER')
    a_sch = models.ForeignKey(Schedule, on_delete=models.CASCADE, verbose_name='SCHEDULE')
    a_check = models.CharField(max_length=50, verbose_name='CHECKUP TYPE')
    a_sta = models.CharField(max_length=15, verbose_name='APPOINTMENT STATUS', choices=asts)
    slot_start = models.TimeField(null=True, blank=True,verbose_name='SLOT START TIME ')
    slot_end = models.TimeField(null=True, blank=True,verbose_name='SLOT END TIME')
    a_cre = models.DateTimeField(auto_now_add=True,verbose_name='CREATED AT')

    def __str__(self):
        return f"{self.a_sch.s_dct_id.r_name} - {self.a_user.r_name} ({self.a_sch.s_date})"


#***********************************PAYMENT*****************************************#

class Payment(models.Model):
    status = [
        ('pending', 'PENDING'),
        ('paid', 'PAID'),
        ('failed', 'FAILED'),
    ]
    p_app = models.ForeignKey(Appointment,on_delete=models.CASCADE,verbose_name='APPOINTMENT')
    p_user = models.ForeignKey(Register, on_delete=models.CASCADE, verbose_name='USER')
    p_amt = models.FloatField(verbose_name='AMOUNT')
    p_mtd = models.CharField(max_length=15,verbose_name='PAYMENT METHOD')
    p_stt = models.CharField(max_length=15,verbose_name='PAYMENT STATUS',choices=status)
    p_date = models.DateTimeField(verbose_name='PAYMENT DATE & TIME',auto_now_add=True)
    p_r_o_id = models.CharField(max_length=50,verbose_name='RAZORPAY ORDER ID',blank=True,null=True)
    p_r_p_id = models.CharField(max_length=50,verbose_name='RAZORPAY PAYMENT ID',blank=True,null=True)
    p_r_sign = models.CharField(max_length=50, verbose_name='RAZORPAY SIGNATURE',blank=True,null=True)
    p_add = models.TextField(verbose_name='ADDRESS')





#***********************************PET CARE CHECKUP ALARM*****************************************#

class CheckupAlarm(models.Model):
    a_sta = [
        ('pending','PENDING'),
        ('active','ACTIVE'),
        ('missed','MISSED'),
        ('cancelled','CANCELLED'),
        ('done','DONE'),
    ]
    c_pet = models.ForeignKey(Pet,on_delete=models.CASCADE,verbose_name='PET')
    c_user = models.ForeignKey(Register, on_delete=models.CASCADE, verbose_name='USER')
    c_chk = models.CharField(max_length=100,verbose_name='CHECKUP TYPE')
    c_date = models.DateField(verbose_name='DATE')
    c_time = models.TimeField(verbose_name='TIME')
    c_stat = models.CharField(max_length=15,verbose_name='STATUS',choices=a_sta)
    c_cre = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.c_chk




#***********************************FEEDBACK*****************************************#

class Feedback(models.Model):
    f_user = models.ForeignKey(Register, on_delete=models.CASCADE, verbose_name='USER')
    f_doc = models.ForeignKey(Appointment,on_delete=models.CASCADE,verbose_name='DOCTOR')
    f_com = models.TextField(verbose_name='COMMENT')
    f_rat = models.CharField(max_length=15,verbose_name='RATING')
    f_cre = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Dr. {self.f_doc.a_sch.s_dct_id.r_name}"

