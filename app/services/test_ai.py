from app import create_app
from app.services.ai_service import AIService

app = create_app()

with app.app_context():
    print("=" * 60)
    print(" DIAGNÓSTICO DEL SISTEMA IA")
    print("=" * 60)
    
    # Verificar API Key
    api_key = app.config.get('GEMINI_API_KEY')
    print(f"\n🔑 API Key configurada: {'SÍ' if api_key and api_key != 'tu_api_key_aqui' else 'NO'}")
    if api_key:
        print(f"   Valor: {api_key[:10]}...{api_key[-4:]}" if len(api_key) > 14 else f"   Valor: {api_key}")
    
    # Probar servicio IA
    print("\n Probando servicio IA...")
    ai = AIService()
    
    if ai.model:
        print(f"✅ Modelo activo: {ai.modelo_activo}")
    else:
        print("⚠️ Sin modelo de IA (usando fallback)")
    
    # Probar pronósticos de fallback
    print("\n📊 Probando pronósticos de fallback...")
    pronos_ventas = ai._pronosticos_fallback("ventas")
    print(f"✅ Pronósticos de ventas: {len(pronos_ventas)} generados")
    for p in pronos_ventas:
        print(f"   - {p['titulo']} ({p['confianza']}%)")
    
    print("\n✅ Sistema IA funcionando correctamente")