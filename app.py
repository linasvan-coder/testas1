import streamlit as st
import requests
import json

# Puslapio konfigūracija
st.set_page_config(
    page_title="Mankštos Planuotojas",
    page_icon="💪",
    layout="wide"
)

def get_workout_plan(age, health_problems, time_per_day, goal, api_key, model):
    """Gauti mankštos planą iš AI modelio"""
    
    # Paruošti užklausą modeliui
    prompt = f"""Sukurk detalų mankštos planą vienai savaitei šiam vartotojui:

Vartotojo informacija:
- Amžius: {age} metai
- Sveikatos problemos: {health_problems}
- Laikas mankštai per dieną: {time_per_day} minutės
- Tikslas: {goal}

Prašau pateikti:
1. Mankštos planą kiekvienai savaitės dienai (Pirmadienis - Sekmadienis)
2. Konkrečius pratimus su pakartojimų skaičiumi
3. Šilimosi ir atsigavimo patarimus
4. Mitybos rekomendacijas

Atsakymą pateik lietuvių kalba, struktūrizuotai ir aiškiai."""

    try:
        response = requests.post(
            'https://openrouter.ai/api/v1/chat/completions',
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json',
                'HTTP-Referer': 'http://localhost:8501',
                'X-Title': 'Workout Planner'
            },
            json={
                'model': model,
                'messages': [
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ],
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content']
        else:
            return f"Klaida: {response.status_code} - {response.text}"
            
    except Exception as e:
        return f"Įvyko klaida: {str(e)}"

# Pagrindinis programos langas
st.title("💪 Asmeninis Mankštos Planuotojas")
st.markdown("---")

# Sidebar su API raktu
with st.sidebar:
    st.header("⚙️ Nustatymai")
    api_key = st.text_input(
        "OpenRouter API raktas",
        type="password",
        help="Įveskite savo OpenRouter API raktą"
    )
    
    model = st.selectbox(
        "Pasirinkite AI modelį",
        options=[
            "mistralai/mistral-7b-instruct:free",
            "google/gemma-2-9b-it:free",
            "meta-llama/llama-3.2-3b-instruct:free",
            "nousresearch/hermes-3-llama-3.1-405b:free",
            "liquid/lfm-40b:free"
        ],
        index=0
    )
    
    st.markdown("---")
    st.markdown("### Apie programą")
    st.info("Ši programa naudoja AI modelį sukurti personalizuotam mankštos planui pagal jūsų poreikius.")

# Pagrindinis turinys
if not api_key:
    st.warning("⚠️ Prašome įvesti OpenRouter API raktą šoninėje juostoje")
else:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Jūsų informacija")
        
        age = st.number_input(
            "Amžius (metais)",
            min_value=16,
            max_value=100,
            value=30,
            step=1
        )
        
        health_problems = st.text_area(
            "Žinomos sveikatos problemos",
            placeholder="Pvz.: nugaros skausmai, kelio trauma, diabetas...\nJei nėra - parašykite 'Nėra'",
            height=100
        )
        
        time_per_day = st.slider(
            "Laikas mankštai per dieną (minutėmis)",
            min_value=10,
            max_value=180,
            value=30,
            step=5
        )
    
    with col2:
        st.subheader("🎯 Jūsų tikslai")
        
        goal = st.radio(
            "Pasirinkite pagrindinį tikslą:",
            options=[
                "Numesti svorio",
                "Priaugti raumenų",
                "Pagerinti bendrą fizinę formą",
                "Padidinti ištvermę"
            ]
        )
        
        st.markdown("---")
        
        generate_button = st.button(
            "🚀 Generuoti mankštos planą",
            type="primary",
            use_container_width=True
        )
    
    # Generuoti planą
    if generate_button:
        if not health_problems.strip():
            st.error("Prašome užpildyti visus laukus!")
        else:
            with st.spinner("⏳ Kuriamas jūsų individualus mankštos planas..."):
                workout_plan = get_workout_plan(
                    age,
                    health_problems,
                    time_per_day,
                    goal,
                    api_key,
                    model
                )
                
                st.markdown("---")
                st.subheader("📅 Jūsų savaitės mankštos planas")
                st.markdown(workout_plan)
                
                # Galimybė atsisiųsti planą
                st.download_button(
                    label="💾 Atsisiųsti planą",
                    data=workout_plan,
                    file_name="mankstos_planas.txt",
                    mime="text/plain"
                )
