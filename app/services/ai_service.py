import google.generativeai as genai
from flask import current_app
import json
from datetime import datetime
import time


# Modelos a probar en orden de preferencia
MODELOS_PRIORIDAD = [
    'gemini-2.5-flash',
    'gemini-2.0-flash',
    'gemini-2.0-flash-lite',
    'gemini-flash-latest',
    'gemini-2.5-flash-lite',
]


class AIService:
    """Servicio de IA con fallback automático entre modelos"""
    
    def __init__(self):
        self.model = None
        self.modelo_activo = None
        
        api_key = current_app.config.get('GEMINI_API_KEY')
        if not api_key or api_key == 'tu_api_key_aqui':
            print("⚠️ API Key no configurada")
            return
        
        try:
            genai.configure(api_key=api_key)
            
            # Probar cada modelo hasta encontrar uno que funcione
            for modelo_nombre in MODELOS_PRIORIDAD:
                try:
                    print(f"🧪 Probando modelo: {modelo_nombre}...")
                    modelo_prueba = genai.GenerativeModel(modelo_nombre)
                    
                    # Prueba simple con timeout corto
                    response = modelo_prueba.generate_content(
                        "Hola",
                        request_options={"timeout": 10}
                    )
                    
                    # Si funciona, usar este modelo
                    self.model = modelo_prueba
                    self.modelo_activo = modelo_nombre
                    print(f"✅ Modelo activo: {modelo_nombre}")
                    break
                    
                except Exception as e:
                    error_msg = str(e)
                    if '429' in error_msg or 'quota' in error_msg.lower():
                        print(f"⚠️ {modelo_nombre}: Cuota agotada, probando siguiente...")
                    elif '404' in error_msg:
                        print(f"⚠️ {modelo_nombre}: No disponible, probando siguiente...")
                    else:
                        print(f"⚠️ {modelo_nombre}: Error - {error_msg[:80]}...")
                    
                    time.sleep(1)
            
            if not self.model:
                print("❌ Ningún modelo disponible. Usando pronósticos predefinidos.")
                
        except Exception as e:
            print(f"❌ Error inicializando IA: {e}")
            self.model = None
    
    def _consultar_gemini(self, prompt, max_retries=2):
        """Envía un prompt a Gemini con reintentos"""
        if not self.model:
            return None
        
        for intento in range(max_retries):
            try:
                response = self.model.generate_content(
                    prompt,
                    generation_config=genai.types.GenerationConfig(
                        temperature=0.7,
                        max_output_tokens=1024,
                    ),
                    request_options={"timeout": 30}
                )
                return response.text
            except Exception as e:
                error_msg = str(e)
                if '429' in error_msg or 'quota' in error_msg.lower():
                    print(f"⚠️ Cuota agotada en intento {intento + 1}")
                    if intento < max_retries - 1:
                        time.sleep(5)
                    continue
                else:
                    current_app.logger.error(f"Error en Gemini: {e}")
                    return None
        
        return None
    
    def generar_pronosticos_ventas(self, datos_ventas, top_productos, formas_pago):
        """Genera 3 pronósticos sobre ventas"""
        prompt = f"""
Eres un analista de negocios experto en retail. Analiza estos datos históricos de ventas y genera EXACTAMENTE 3 pronósticos estratégicos.

DATOS HISTÓRICOS:
- Ventas de los últimos 30 días (en Bs): {json.dumps(datos_ventas)}
- Top 5 productos más vendidos: {json.dumps(top_productos)}
- Distribución por forma de pago: {json.dumps(formas_pago)}

FECHA ACTUAL: {datetime.now().strftime('%d/%m/%Y')}

Genera 3 pronósticos en formato JSON con esta estructura EXACTA (sin texto adicional):
[
    {{"titulo": "Título breve del pronóstico", "prediccion": "Descripción detallada (2-3 oraciones)", "confianza": 85, "tipo": "ventas"}},
    {{"titulo": "...", "prediccion": "...", "confianza": 75, "tipo": "productos"}},
    {{"titulo": "...", "prediccion": "...", "confianza": 80, "tipo": "estrategia"}}
]

Responde SOLO el JSON, sin texto adicional, sin markdown.
"""
        respuesta = self._consultar_gemini(prompt)
        return self._parsear_respuesta(respuesta, "ventas")
    
    def generar_pronosticos_compras(self, datos_compras, mas_vendidos, menos_vendidos):
        """Genera 3 pronósticos sobre compras"""
        prompt = f"""
Eres un experto en gestión de inventario. Analiza estos datos y genera EXACTAMENTE 3 pronósticos.

DATOS:
- Pedidos recientes: {json.dumps(datos_compras)}
- Productos más vendidos: {json.dumps(mas_vendidos)}
- Productos menos vendidos: {json.dumps(menos_vendidos)}

FECHA ACTUAL: {datetime.now().strftime('%d/%m/%Y')}

Genera 3 pronósticos en formato JSON EXACTO:
[
    {{"titulo": "Título breve", "prediccion": "Descripción (2-3 oraciones)", "confianza": 80, "tipo": "inventario"}},
    {{"titulo": "...", "prediccion": "...", "confianza": 75, "tipo": "proveedores"}},
    {{"titulo": "...", "prediccion": "...", "confianza": 85, "tipo": "compras"}}
]

Responde SOLO el JSON.
"""
        respuesta = self._consultar_gemini(prompt)
        return self._parsear_respuesta(respuesta, "compras")
    
    def generar_pronosticos_clientes(self, total_clientes, clientes_activos, ventas_por_cliente):
        """Genera 3 pronósticos sobre clientes"""
        prompt = f"""
Eres un experto en marketing. Analiza estos datos y genera EXACTAMENTE 3 pronósticos.

DATOS:
- Total de clientes: {total_clientes}
- Clientes activos: {clientes_activos}
- Ventas por cliente: {json.dumps(ventas_por_cliente)}

FECHA ACTUAL: {datetime.now().strftime('%d/%m/%Y')}

Genera 3 pronósticos en formato JSON EXACTO:
[
    {{"titulo": "Título breve", "prediccion": "Descripción (2-3 oraciones)", "confianza": 80, "tipo": "fidelizacion"}},
    {{"titulo": "...", "prediccion": "...", "confianza": 75, "tipo": "crecimiento"}},
    {{"titulo": "...", "prediccion": "...", "confianza": 85, "tipo": "segmentacion"}}
]

Responde SOLO el JSON.
"""
        respuesta = self._consultar_gemini(prompt)
        return self._parsear_respuesta(respuesta, "clientes")
    
    def _parsear_respuesta(self, respuesta, tipo):
        """Parsea la respuesta JSON de Gemini"""
        if not respuesta:
            return self._pronosticos_fallback(tipo)
        
        try:
            respuesta_limpia = respuesta.strip()
            if respuesta_limpia.startswith('```'):
                lineas = respuesta_limpia.split('\n')
                respuesta_limpia = '\n'.join(lineas[1:-1])
            
            pronosticos = json.loads(respuesta_limpia)
            
            if not isinstance(pronosticos, list) or len(pronosticos) != 3:
                return self._pronosticos_fallback(tipo)
            
            for p in pronosticos:
                if not all(k in p for k in ['titulo', 'prediccion', 'confianza', 'tipo']):
                    return self._pronosticos_fallback(tipo)
            
            return pronosticos
            
        except json.JSONDecodeError as e:
            current_app.logger.error(f"Error parseando JSON: {e}")
            return self._pronosticos_fallback(tipo)
    
    def _pronosticos_fallback(self, tipo):
        """Pronósticos de respaldo si Gemini falla"""
        fallbacks = {
            "ventas": [
                {"titulo": "Tendencia estable", "prediccion": "Las ventas muestran un patrón estable. Se recomienda mantener la estrategia actual y optimizar el inventario.", "confianza": 70, "tipo": "ventas"},
                {"titulo": "Productos estrella", "prediccion": "Los productos más vendidos continuarán con alta demanda el próximo mes. Asegura stock suficiente.", "confianza": 65, "tipo": "productos"},
                {"titulo": "Optimizar pagos", "prediccion": "Considera ofrecer más opciones de pago para aumentar las conversiones y fidelizar clientes.", "confianza": 60, "tipo": "estrategia"}
            ],
            "compras": [
                {"titulo": "Reabastecimiento necesario", "prediccion": "Los productos más vendidos necesitarán reabastecimiento en las próximas 2 semanas.", "confianza": 70, "tipo": "inventario"},
                {"titulo": "Proveedores clave", "prediccion": "Prioriza los proveedores con mejor tiempo de entrega para productos críticos.", "confianza": 65, "tipo": "proveedores"},
                {"titulo": "Compras por volumen", "prediccion": "Negocia compras por volumen para reducir costos en productos de alta rotación.", "confianza": 75, "tipo": "compras"}
            ],
            "clientes": [
                {"titulo": "Programa de fidelización", "prediccion": "Implementa un programa de puntos para retener clientes frecuentes y aumentar el ticket promedio.", "confianza": 70, "tipo": "fidelizacion"},
                {"titulo": "Crecimiento proyectado", "prediccion": "La base de clientes podría crecer un 15% el próximo trimestre con campañas segmentadas.", "confianza": 60, "tipo": "crecimiento"},
                {"titulo": "Segmentación inteligente", "prediccion": "Segmenta clientes por frecuencia de compra para campañas personalizadas y mayor conversión.", "confianza": 75, "tipo": "segmentacion"}
            ]
        }
        return fallbacks.get(tipo, fallbacks["ventas"])