from django.contrib import admin
from .models import *
from django.http import HttpResponse
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from django.db.models import Count, Sum
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime

def generate_receipt(modeladmin, request, queryset):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="payment_receipt.pdf"'

    doc = SimpleDocTemplate(response, pagesize=letter)
    styles = getSampleStyleSheet()

    elements = []

    for obj in queryset:

        # ===== COMPANY HEADER =====
        elements.append(Paragraph("<b>PET CARE SYSTEM</b>", styles['Title']))
        elements.append(Paragraph("Ahmedabad, Gujarat", styles['Normal']))
        elements.append(Paragraph("Email: support@petcare.com | Phone: +91 9876543210", styles['Normal']))
        elements.append(Spacer(1, 20))

        # ===== RECEIPT TITLE =====
        elements.append(Paragraph("<b>PAYMENT RECEIPT</b>", styles['Heading2']))
        elements.append(Spacer(1, 15))

        # ===== CUSTOMER + RECEIPT INFO =====
        info_data = [
            ['Customer Name:', obj.p_user.r_name],
            ['Email:', obj.p_user.r_email],
            ['Contact:', obj.p_user.r_cont],
            ['Receipt Date:', str(obj.p_date)],
            ['Receipt ID:', obj.p_r_p_id or 'N/A'],
        ]

        info_table = Table(info_data, colWidths=[150, 250])
        info_table.setStyle(TableStyle([
            ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
            ('BACKGROUND', (0,0), (0,-1), colors.lightgrey),
        ]))

        elements.append(info_table)
        elements.append(Spacer(1, 20))

        # ===== APPOINTMENT DETAILS =====
        elements.append(Paragraph("<b>Appointment Details</b>", styles['Heading3']))
        elements.append(Spacer(1, 10))

        app_data = [
            ['Doctor', obj.p_app.a_sch.s_dct_id.r_name],
            ['Date', str(obj.p_app.a_sch.s_date)],
            ['Checkup Type', obj.p_app.a_check],
        ]

        app_table = Table(app_data, colWidths=[150, 250])
        app_table.setStyle(TableStyle([
            ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ]))

        elements.append(app_table)
        elements.append(Spacer(1, 20))

        # ===== PAYMENT DETAILS TABLE =====
        elements.append(Paragraph("<b>Payment Summary</b>", styles['Heading3']))
        elements.append(Spacer(1, 10))

        pay_data = [
            ['Description', 'Details'],
            ['Amount Paid', f"₹ {obj.p_amt}"],
            ['Payment Method', obj.p_mtd],
            ['Payment Status', obj.p_stt.upper()],
            ['Order ID', obj.p_r_o_id or 'N/A'],
        ]

        pay_table = Table(pay_data, colWidths=[200, 200])
        pay_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.darkblue),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('GRID', (0,0), (-1,-1), 1, colors.black),
            ('BACKGROUND', (0,1), (-1,-1), colors.whitesmoke),
        ]))

        elements.append(pay_table)
        elements.append(Spacer(1, 25))

        # ===== ADDRESS =====
        elements.append(Paragraph(f"<b>Billing Address:</b> {obj.p_add}", styles['Normal']))
        elements.append(Spacer(1, 20))

        # ===== FOOTER =====
        elements.append(Paragraph("This is a computer-generated receipt.", styles['Italic']))
        elements.append(Paragraph("Thank you for trusting our Pet Care Service 🐾", styles['Italic']))
        elements.append(Spacer(1, 40))

    doc.build(elements)
    return response

generate_receipt.short_description = "Download Payment Receipt"


# ===== ADMIN REGISTER =====
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id','p_app','p_user','p_amt','p_mtd','p_stt','p_date','p_r_o_id','p_add']
    list_filter = ['p_stt', 'p_date']
    actions = [generate_receipt]

# Register your models here.
@admin.register(State)
class State_Admin(admin.ModelAdmin):
    list_display = ['id','state_name']

@admin.register(City)
class State_Admin(admin.ModelAdmin):
    list_display = ['id','c_name','state']

@admin.register(Location)
class Location_Admin(admin.ModelAdmin):
    list_display = ['id','l_add','l_city','l_stat','l_pin']

# @admin.register(Register)
# class Register_Admin(admin.ModelAdmin):
#     list_display = ['id','r_name','r_role','r_email','r_pass','r_cont','r_image','r_sta']

@admin.register(DoctorProfile)
class Doctorprofile_Admin(admin.ModelAdmin):
    list_display = ['id','d_name','d_type','d_image','d_s_time','d_e_time','d_add','d_loc','d_desc','d_fee']

@admin.register(UserProfile)
class Userprofile_Admin(admin.ModelAdmin):
    list_display = ['id','u_name','u_image','u_add','u_dob','u_pro','u_bio']

@admin.register(ContactDetails)
class ContactDetails_Admin(admin.ModelAdmin):
    list_display = ['id','c_name','c_email','c_sub','c_mes','c_tp']

@admin.register(Healthcare)
class Healthcare_Admin(admin.ModelAdmin):
    list_display = ['id','h_d_id','hc_image','h_title','h_note','h_crea']

@admin.register(Pet)
class Pet_Admin(admin.ModelAdmin):
    list_display = ['id','p_name','pet_img','p_type','p_user','p_gen','p_weight','p_status']

@admin.register(Schedule)
class Schedule_Admin(admin.ModelAdmin):
    list_display = ['id','s_dct_id','s_day','s_date','s_s_time','s_e_time','s_stat','s_cre']

# @admin.register(Appointment)
# class Appointment_Admin(admin.ModelAdmin):
#     list_display = ['id','a_user','a_sch','a_check','a_sta','slot_start','slot_end','a_cre']

# @admin.register(Payment)
# class Payment_Admin(admin.ModelAdmin):
#     list_display = ['id','p_app','p_user','p_amt','p_mtd','p_stt','p_date','p_r_o_id','p_add']

@admin.register(CheckupAlarm)
class Checkupalarm_Admin(admin.ModelAdmin):
    list_display = ['id','c_pet','c_user','c_chk','c_date','c_time','c_stat','c_cre']

@admin.register(Feedback)
class Feedback_Admin(admin.ModelAdmin):
    list_display = ['id','f_user','__str__','f_com','f_rat','f_cre']


def generate_register_receipt(modeladmin, request, queryset):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="register_receipt.pdf"'

    doc = SimpleDocTemplate(response, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    for obj in queryset:

        elements.append(Paragraph("<b>PET CARE SYSTEM</b>", styles['Title']))
        elements.append(Paragraph("User Registration Receipt", styles['Heading2']))
        elements.append(Spacer(1, 20))

        data = [
            ['Field', 'Details'],
            ['User ID', obj.id],
            ['Name', obj.r_name],
            ['Role', obj.r_role],
            ['Email', obj.r_email],
            ['Contact', obj.r_cont],
            ['Status', obj.r_sta],
        ]

        table = Table(data, colWidths=[200, 250])
        table.setStyle(TableStyle([
            ('GRID', (0,0), (-1,-1), 1, colors.black),
            ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ]))

        elements.append(table)
        elements.append(Spacer(1, 30))

        elements.append(Paragraph("This is a system-generated registration receipt.", styles['Italic']))
        elements.append(Spacer(1, 40))

    doc.build(elements)
    return response

generate_register_receipt.short_description = "Download Register Receipt"


@admin.register(Register)
class Register_Admin(admin.ModelAdmin):
    list_display = ['id','r_name','r_role','r_email','r_pass','r_cont','r_image','r_sta']
    list_filter = ['r_role', 'r_sta']
    search_fields = ['r_name', 'r_email']
    actions = [generate_register_receipt]


def generate_appointment_receipt(modeladmin, request, queryset):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="appointment_receipt.pdf"'

    doc = SimpleDocTemplate(response, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    for obj in queryset:

        elements.append(Paragraph("<b>PET CARE SYSTEM</b>", styles['Title']))
        elements.append(Paragraph("Appointment Receipt", styles['Heading2']))
        elements.append(Spacer(1, 20))

        data = [
            ['Field', 'Details'],
            ['Appointment ID', obj.id],
            ['User', obj.a_user.r_name],
            ['Doctor', obj.a_sch.s_dct_id.r_name],
            ['Checkup Type', obj.a_check],
            ['Date', str(obj.a_sch.s_date)],
            ['Time Slot', f"{obj.slot_start} - {obj.slot_end}"],
            ['Status', obj.a_sta],
        ]

        table = Table(data, colWidths=[200, 250])
        table.setStyle(TableStyle([
            ('GRID', (0,0), (-1,-1), 1, colors.black),
            ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ]))

        elements.append(table)
        elements.append(Spacer(1, 30))

        elements.append(Paragraph("Doctor appointment successfully booked.", styles['Italic']))
        elements.append(Spacer(1, 40))

    doc.build(elements)
    return response

generate_appointment_receipt.short_description = "Download Appointment Receipt"


@admin.register(Appointment)
class Appointment_Admin(admin.ModelAdmin):
    list_display = ['id','a_user','a_sch','a_check','a_sta','slot_start','slot_end','a_cre']
    list_filter = ['a_sta', 'a_sch__s_date']
    search_fields = ['a_user__r_name', 'a_sch__s_dct_id__r_name']
    actions = [generate_appointment_receipt]




def generate_summary_report(request):

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="kindvet_summary_report.pdf"'

    doc = SimpleDocTemplate(response, pagesize=landscape(letter),
                             leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40)

    # Colors
    DARK_TEAL      = colors.HexColor('#0D4F5C')
    MID_TEAL       = colors.HexColor('#1A7A8A')
    LIGHT_TEAL     = colors.HexColor('#E8F4F6')
    ACCENT_GOLD    = colors.HexColor('#C8972A')
    ROW_ALT        = colors.HexColor('#F5FBFC')
    TOTAL_BG       = colors.HexColor('#D4EEF2')
    DOCTOR_COLOR   = colors.HexColor('#B22222')
    BORDER_COLOR   = colors.HexColor('#A0CDD4')
    FOOTER_GRAY    = colors.HexColor('#555555')
    GRAND_TOTAL_BG = colors.HexColor('#0D4F5C')

    # ── Styles ────────────────────────────────────────────────────
    title_style = ParagraphStyle('MainTitle', fontSize=30, fontName='Helvetica-Bold',textColor=DARK_TEAL, alignment=TA_CENTER, leading=36)
    subtitle_style = ParagraphStyle('SubTitle', fontSize=12, fontName='Helvetica-Oblique',textColor=ACCENT_GOLD, alignment=TA_CENTER,spaceBefore=6, leading=16)
    meta_style     = ParagraphStyle('Meta', fontSize=8, fontName='Helvetica',textColor=FOOTER_GRAY, alignment=TA_RIGHT)
    hdr_style      = ParagraphStyle('Hdr',  fontSize=9, fontName='Helvetica-Bold',textColor=colors.white, alignment=TA_CENTER, leading=12)
    doc_style      = ParagraphStyle('Doc',  fontSize=9, fontName='Helvetica-Bold',textColor=DOCTOR_COLOR, alignment=TA_LEFT)
    cell_style     = ParagraphStyle('Cell', fontSize=8, fontName='Helvetica',textColor=colors.HexColor('#222222'), alignment=TA_CENTER)
    bold_cell      = ParagraphStyle('BoldCell', fontSize=8, fontName='Helvetica-Bold',textColor=DARK_TEAL, alignment=TA_CENTER)
    total_lbl      = ParagraphStyle('TotalLbl', fontSize=9, fontName='Helvetica-Bold',textColor=DARK_TEAL, alignment=TA_LEFT)
    grand_cell     = ParagraphStyle('GrandCell', fontSize=9, fontName='Helvetica-Bold',textColor=colors.white, alignment=TA_CENTER)
    stat_style     = ParagraphStyle('Stat', fontSize=9, fontName='Helvetica-Bold',textColor=DARK_TEAL, alignment=TA_CENTER, leading=14)
    thankyou_style = ParagraphStyle('ThankYou', fontSize=22, fontName='Helvetica-Bold',textColor=DARK_TEAL, alignment=TA_CENTER,spaceBefore=10, spaceAfter=4, leading=28)
    footer_note    = ParagraphStyle('FooterNote', fontSize=10, fontName='Helvetica-Oblique',textColor=FOOTER_GRAY, alignment=TA_CENTER, leading=14)

    elements = []

    # ── HEADER ────────────────────────────────────────────────────
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("Kindvet \u2013 The Era of Veterinary Care", title_style))
    elements.append(Spacer(1, 6))
    elements.append(HRFlowable(width="100%", thickness=2.5, color=ACCENT_GOLD, lineCap='round', spaceAfter=6))
    elements.append(Paragraph("Monthly Doctor Performance &amp; Payment Report", subtitle_style))
    elements.append(Spacer(1, 6))
    elements.append(HRFlowable(width="100%", thickness=1, color=BORDER_COLOR, spaceAfter=4))
    now = datetime.now().strftime("%d %b %Y, %I:%M %p")
    elements.append(Paragraph(f"Generated On: {now}", meta_style))
    elements.append(Spacer(1, 10))

    # ── TABLE ─────────────────────────────────────────────────────
    COL_W = [90, 48, 115, 82, 90, 95, 68, 72]
    headers = [
        Paragraph('Doctor<br/>Name',         hdr_style),
        Paragraph('No.',                      hdr_style),
        Paragraph('Checkup Type',             hdr_style),
        Paragraph('Payment<br/>Mode',         hdr_style),
        Paragraph('Payment<br/>Amount (Rs.)', hdr_style),
        Paragraph('Payment Date',             hdr_style),
        Paragraph('Pet<br/>Name',             hdr_style),
        Paragraph('Owner<br/>Name',           hdr_style),
    ]
    table_data  = [headers]
    row_styles  = []
    current_row = 1
    grand_total_appts = grand_total_earnings = 0
    doctors = Register.objects.filter(r_role='doctor')

    for doc_obj in doctors:
        appointments = Appointment.objects.filter(a_sch__s_dct_id=doc_obj)
        doc_count    = appointments.count()

        doc_earnings = Payment.objects.filter(
            p_app__a_sch__s_dct_id=doc_obj
        ).aggregate(total=Sum('p_amt'))['total'] or 0

        grand_total_appts    += doc_count
        grand_total_earnings += doc_earnings

        for idx, appt in enumerate(appointments):
            payment   = Payment.objects.filter(p_app=appt).first()
            pet       = Pet.objects.filter(p_user=appt.a_user).first()
            pet_name  = pet.p_name if pet else '-'
            owner     = appt.a_user.r_name if appt.a_user else '-'
            pay_mode  = payment.p_mtd if payment else '-'
            pay_amt   = f"{int(payment.p_amt):,}" if payment else '-'
            pay_date  = payment.p_date.strftime('%d/%m/%Y') if payment else '-'
            bg        = ROW_ALT if idx % 2 == 0 else colors.white
            name_cell = Paragraph(doc_obj.r_name, doc_style) if idx == 0 else Paragraph('', cell_style)

            table_data.append([name_cell, Paragraph(str(idx+1), cell_style),
                                Paragraph(appt.a_check, cell_style), Paragraph(pay_mode, cell_style),
                                Paragraph(pay_amt, cell_style), Paragraph(pay_date, cell_style),
                                Paragraph(pet_name, cell_style), Paragraph(owner, cell_style)])
            row_styles.append((bg, current_row)); current_row += 1

        table_data.append([Paragraph('<b>Total</b>', total_lbl),
                            Paragraph(f'<b>{doc_count}</b>', bold_cell), Paragraph('', bold_cell),
                            Paragraph('<b>\u2014</b>', bold_cell),
                            Paragraph(f'<b>Rs. {int(doc_earnings):,}</b>', bold_cell),
                            Paragraph('<b>\u2014</b>', bold_cell), Paragraph('<b>\u2014</b>', bold_cell),
                            Paragraph('<b>\u2014</b>', bold_cell)])
        row_styles.append((TOTAL_BG, current_row)); current_row += 1
        table_data.append([''] * 8)
        row_styles.append((colors.white, current_row)); current_row += 1

    GT = ParagraphStyle('GT', fontSize=9, fontName='Helvetica-Bold',textColor=colors.white, alignment=TA_LEFT)
    table_data.append([Paragraph('<b>GRAND TOTAL</b>', GT),
                        Paragraph(f'<b>{grand_total_appts}</b>', grand_cell),
                        Paragraph('', grand_cell), Paragraph('\u2014', grand_cell),
                        Paragraph(f'<b>Rs. {int(grand_total_earnings):,}</b>', grand_cell),
                        Paragraph('\u2014', grand_cell), Paragraph('\u2014', grand_cell),
                        Paragraph('\u2014', grand_cell)])
    row_styles.append((GRAND_TOTAL_BG, current_row))

    ts = TableStyle([
        ('BACKGROUND',    (0,0),(-1,0), DARK_TEAL),
        ('FONTNAME',      (0,0),(-1,0), 'Helvetica-Bold'),
        ('TOPPADDING',    (0,0),(-1,0), 9), ('BOTTOMPADDING',(0,0),(-1,0), 9),
        ('LINEBELOW',     (0,0),(-1,0), 2, ACCENT_GOLD),
        ('ALIGN',         (0,0),(-1,-1),'CENTER'), ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('GRID',          (0,0),(-1,-1), 0.4, BORDER_COLOR),
        ('TOPPADDING',    (0,1),(-1,-1), 5), ('BOTTOMPADDING',(0,1),(-1,-1), 5),
        ('LEFTPADDING',   (0,0),(-1,-1), 6), ('RIGHTPADDING',(0,0),(-1,-1), 6),
        ('ALIGN',         (0,1),(0,-1), 'LEFT'), ('ALIGN',(2,1),(2,-1),'LEFT'),
    ])
    for (bg, ridx) in row_styles:
        ts.add('BACKGROUND',(0,ridx),(-1,ridx), bg)

    main_table = Table(table_data, colWidths=COL_W, repeatRows=1)
    main_table.setStyle(ts)
    elements.append(main_table)

    # ── SUMMARY BAR ───────────────────────────────────────────────
    elements.append(Spacer(1, 14))
    summary_table = Table([[
        Paragraph(f'<b>Total Doctors</b><br/>{doctors.count()}',           stat_style),
        Paragraph(f'<b>Total Appointments</b><br/>{grand_total_appts}',    stat_style),
        Paragraph(f'<b>Total Earnings</b><br/>Rs. {int(grand_total_earnings):,}', stat_style),
        Paragraph(f'<b>Generated On</b><br/>{now}',                         stat_style),
    ]], colWidths=[140, 150, 150, 145])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,-1), LIGHT_TEAL),
        ('BOX',(0,0),(-1,-1),1.2,MID_TEAL),
        ('INNERGRID',(0,0),(-1,-1),0.5,BORDER_COLOR),
        ('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),9),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
    ]))
    elements.append(summary_table)

    # ── FOOTER ────────────────────────────────────────────────────
    elements.append(Spacer(1, 18))
    elements.append(HRFlowable(width="100%", thickness=1.5, color=BORDER_COLOR, spaceAfter=10))
    elements.append(Paragraph(
        "This is the report of all over month in store data. This data generated by computer.",footer_note))
    elements.append(Spacer(1, 12))
    elements.append(HRFlowable(width="60%", thickness=1, color=ACCENT_GOLD, spaceAfter=8))
    elements.append(Paragraph("\U0001f43e  Thank You !  \U0001f43e", thankyou_style))
    elements.append(HRFlowable(width="60%", thickness=1, color=ACCENT_GOLD, spaceBefore=8))

    doc.build(elements)
    return response