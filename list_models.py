from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

print("📋 Modelos disponibles en tu cuenta:")
print("=" * 70)

modelos_disponibles = []
for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        modelos_disponibles.append(model.name)
        print(f"✅ {model.name}")
        print(f"   Display: {model.display_name}")
        print()

if not modelos_disponibles:
    print("❌ No hay modelos disponibles. Verifica tu API Key.")
else:
    print(f"\n🎯 Total: {len(modelos_disponibles)} modelos disponibles")
    print("\n💡 Usa el primer modelo de la lista en tu código")