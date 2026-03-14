import google.generativeai as genai
import os
import csv
from datetime import datetime
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage
import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# 1. Cargar variables de entorno y configurar Gemini
load_dotenv(dotenv_path="../.env")
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

# --- DEFINICIÓN DE HERRAMIENTAS (Tus "Servidores" Locales) ---

def leer_tareas_csv() -> str:
    """Lee el archivo CSV de tareas y devuelve su contenido."""
    try:
        with open('../data/tareas.csv', mode='r', encoding='utf-8') as archivo:
            return archivo.read()
    except FileNotFoundError:
        return "Error: No se encontró el archivo tareas.csv"

def crear_evento_calendario(nombre_tarea: str, fecha_entrega: str) -> str:
    """Crea un evento real en Google Calendar con recordatorio."""
    SCOPES = ['https://www.googleapis.com/auth/calendar']
    creds = None
    
    # El archivo token.json guarda tus permisos para no loguearte cada vez
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    # Si no hay credenciales válidas, te pide iniciar sesión en el navegador
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    try:
        service = build('calendar', 'v3', credentials=creds)

        # Configurar el evento (ISO 8601)
        # Asumimos que la tarea dura 1 hora para el calendario
        evento = {
            'summary': f'📝 Tarea: {nombre_tarea}',
            'description': f'Entrega de curso gestionada por Agente IA',
            'start': {
                'dateTime': f'{fecha_entrega.replace(" ", "T")}:00',
                'timeZone': 'America/Guatemala',
            },
            'end': {
                'dateTime': f'{fecha_entrega.replace(" ", "T")}:00', # Ajustar si quieres duración
                'timeZone': 'America/Guatemala',
            },
            'reminders': {
                'useDefault': False,
                'overrides': [
                    {'method': 'popup', 'minutes': 60},
                ],
            },
        }

        evento_creado = service.events().insert(calendarId='primary', body=evento).execute()
        print(f"📅 [CALENDARIO REAL] Evento creado: {evento_creado.get('htmlLink')}")
        return f"Éxito: Evento creado en el calendario para {nombre_tarea}"

    except Exception as e:
        print(f"❌ Error en Calendario: {e}")
        return f"Error: {e}"

def enviar_correo_alerta(nombre_tarea: str, fecha_entrega: str) -> str:
    """Envía un correo real de alerta crítica para tareas atrasadas."""
    correo_origen = os.environ.get("MI_CORREO")
    password = os.environ.get("MI_CONTRASENA_APP")
    
    # Vamos a hacer que el agente te envíe el correo a ti mismo
    correo_destino = correo_origen 

    # Crear el mensaje
    msg = EmailMessage()
    msg.set_content(f"¡Hola!\n\nTu agente académico detectó que la tarea '{nombre_tarea}' venció el {fecha_entrega} y sigue pendiente.\n\n¡Es hora de revisarlo!")
    msg['Subject'] = f"⚠️ ALERTA URGENTE: Tarea Vencida - {nombre_tarea}"
    msg['From'] = correo_origen
    msg['To'] = correo_destino

    try:
        # Conectarse a Gmail y enviar
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(correo_origen, password)
        server.send_message(msg)
        server.quit()
        
        print(f"📧 [GMAIL REAL] ¡Correo de alerta enviado exitosamente sobre la tarea {nombre_tarea}!")
        return f"Éxito: Correo enviado a {correo_destino}"
    
    except Exception as e:
        print(f"❌ Error al enviar el correo: {e}")
        return f"Error al enviar el correo: {e}"
# --- CONFIGURACIÓN DEL AGENTE ---

# Leer las instrucciones desde tu archivo Markdown
with open('../GEMINI.md', 'r', encoding='utf-8') as f:
    instrucciones_sistema = f.read()

# Crear el modelo proporcionándole las herramientas (funciones)
modelo = genai.GenerativeModel(
    model_name='gemini-2.5-flash', # Puedes usar gemini-1.5-pro o flash
    tools=[leer_tareas_csv, crear_evento_calendario, enviar_correo_alerta],
    system_instruction=instrucciones_sistema
)

# --- EJECUCIÓN ---
def iniciar_agente():
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M")
    print("Iniciando Agente de Gestión Académica...\n")
    
    chat = modelo.start_chat(enable_automatic_function_calling=True)
    
    # El prompt inicial que dispara la lógica
    prompt = (
        f"Hoy es {fecha_actual}. "
        "Por favor, lee el archivo de tareas usando la herramienta correspondiente y "
        "ejecuta las acciones de Calendario o Alerta Crítica según tus instrucciones."
    )
    
    respuesta = chat.send_message(prompt)
    
    print("\n--- Resumen del Agente ---")
    print(respuesta.text)

if __name__ == "__main__":
    iniciar_agente()