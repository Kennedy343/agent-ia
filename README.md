# 🤖 Agente de Gestión Académica con Gemini e IA

Este es un proyecto de automatización inteligente que utiliza la API de Google Gemini para procesar tareas académicas, sincronizarlas con Google Calendar y enviar alertas críticas vía Gmail ante incumplimientos.

## 🚀 Funcionalidades
- **Lectura Inteligente**: Procesa archivos CSV con listas de tareas.
- **Sincronización de Calendario**: Crea recordatorios automáticos en Google Calendar para tareas pendientes.
- **Alertas Críticas**: Detecta tareas vencidas y envía notificaciones por correo electrónico de forma autónoma.
- **Zona Horaria**: Configurado específicamente para `America/Guatemala`.

## 🛠️ Tecnologías utilizadas
- **Python 3.x**
- **Google Generative AI SDK** (Gemini)
- **Google Calendar API** (OAuth 2.0)
- **SMTPLIB** (Envío de correos seguros)
- **Python-Dotenv** (Gestión de variables de entorno)

## 📋 Requisitos previos
1. Una **API Key** de [Google AI Studio](https://aistudio.google.com/).
2. Un archivo de **Credenciales de OAuth 2.0** (App de escritorio) desde [Google Cloud Console](https://console.cloud.google.com/).
3. Una **Contraseña de aplicación** de Gmail para el envío de alertas.

## ⚙️ Instalación y Configuración

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Kennedy343/agent-ia.git
   cd mi_agente_academico
   ```

   
2. **Instalar dependencias**
```bash
  pip install google-generativeai python-dotenv google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

3. **Variables de entorno**
Crea un archivo .env en la carpeta agent/ basándote en el archivo .env.example
<br>
GEMINI_API_KEY=Tu_Clave_Aqui
<br>
MI_CORREO=tu_correo@gmail.com
<br>
MI_CONTRASENA_APP=tu_password_de_16_letras

4. **Credenciales**
Credenciales de Google:
Coloca tu archivo credentials.json dentro de la carpeta agent/.

5. Ejecucion
Para iniciar el agente, navega a la carpeta del código y ejecuta:
```bash
cd agent
python main.py
```