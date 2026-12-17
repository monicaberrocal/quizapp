import os
from django.template.loader import render_to_string
from resend
from django.utils.html import strip_tags

FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
RESEND_API_KEY = os.getenv("RESEND_API_KEY", "null")

def send_activation_email(request, usuario, link_activacion):
    html_content = render_to_string("quiz/registro/email/activacion.html", {
        "usuario": usuario.first_name,
        "link_activacion": link_activacion,
    })

    subject = "🔐 Activa tu cuenta en nuestra plataforma"

    send_email(subject, html_content, [usuario.email])

def send_info_email(usuario):
    destinataries = "gemastudiesapp@gmail.com"
    subject = "Nuevo usuario"
    html_content = "Se ha registrado un nuevo usuario: " + usuario.first_name + ".\nCon email: " + usuario.email
    send_email(subject, html_content, destinataries)

def send_email(subject, html_content, destinataries):
    resend.api_key = RESEND_API_KEY
    resend.Emails.send({
        "from": "GemaStudies <gemastudiesapp@gmail.com>",
        "to": destinataries,
        "subject": subject,
        "html": strip_tags(html_content)
    })
    
def send_log_email(message):
    destinataries = "gemastudiesapp@gmail.com"
    subject = "Execution error"
    send_email(subject, message, destinataries)
    
def send_error_email(tema_name, user_email, asignatura_name):
    html_content = render_to_string("quiz/error_questions_generation.html", {
        "tema": tema_name,
        "asignatura": asignatura_name
    })

    subject = "❌ Error al generar las preguntas"
    send_email(subject, html_content, [user_email])

def send_success_email(tema, user_email):
    link = f"{FRONTEND_URL}/temas/{tema.id}"

    html_content = render_to_string("quiz/success_questions_generation.html", {
        "tema": tema.nombre,
        "asignatura": tema.asignatura.nombre,
        "quiz_link": link
    })

    subject = "✅ Tus preguntas están listas!"
    send_email(subject, html_content, [user_email])