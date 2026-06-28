from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

api_key = os.getenv('GEMINI_API_KEY')
print(f"🔑 API Key cargada: {api_key[:10]}...{api_key[-4:]}" if api_key else "❌ API Key NO encontrada")

if api_key and api_key != 'tu_api_key_aqui':
    try:
        genai.configure(api_key=api_key)
        
        # Probar con modelo más ligero
        model = genai.GenerativeModel('gemini-2.0-flash-lite')
        
        print("\n🧪 Probando conexión con gemini-2.0-flash-lite...")
        response = model.generate_content("Saluda en español en una frase corta")
        
        print(f"✅ ¡CONEXIÓN EXITOSA!")
        print(f"🤖 Gemini respondió: {response.text}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
else:
    print("❌ Configura tu API Key en el archivo .env")