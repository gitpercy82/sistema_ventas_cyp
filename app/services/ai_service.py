import google.generativeai as genai
from flask import current_app
import json

class AIService:
    def __init__(self):
        genai.configure(api_key=current_app.config['GEMINI_API_KEY'])
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def generar_pronosticos(self, datos_ventas, datos_productos, datos_clientes):
        """Genera 3 pronósticos usando Gemini"""
        prompt = f"""
        Eres un analista de negocios experto. Basado en estos datos históricos:
        
        VENTAS (últimos 30 días): {json.dumps(datos_ventas)}
        PRODUCTOS MÁS VENDIDOS: {json.dumps(datos_productos)}
        CLIENTES ACTIVOS: {datos_clientes}
        
        Genera EXACTAMENTE 3 pronósticos en formato JSON con esta estructura:
        [
            {{"titulo": "...", "prediccion": "...", "confianza": 85}},
            {{"titulo": "...", "prediccion": "...", "confianza": 75}},
            {{"titulo": "...", "prediccion": "...", "confianza": 80}}
        ]
        
        Los pronósticos deben ser sobre:
        1. Tendencia de ventas para el próximo mes
        2. Productos con mayor potencial
        3. Recomendación estratégica
        
        Responde SOLO el JSON, sin texto adicional.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return json.loads(response.text)
        except Exception as e:
            current_app.logger.error(f"Error IA: {e}")
            return [
                {"titulo": "Pronóstico no disponible", 
                 "prediccion": "Verifica tu API key de Gemini", 
                 "confianza": 0}
            ] * 3