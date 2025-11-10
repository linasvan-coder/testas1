# Mankštos Planuotojas 💪

Asmeninis mankštos planuotojas naudojant AI (Gemma 2 modelį).

## Aprašymas

Ši aplikacija leidžia vartotojams gauti personalizuotą savaitės mankštos planą pagal:
- Amžių
- Sveikatos būklę
- Turimą laiką
- Pageidaujamus tikslus (numesti svorio, priaugti raumenų, pagerinti formą)

## Kaip paleisti

1. Įdiekite reikalingas priklausomybes:
```bash
pip install -r requirements.txt
```

2. Paleiskite aplikaciją:
```bash
streamlit run app.py
```

3. Naršyklėje atidarykite nurodytą adresą (paprastai http://localhost:8501)

4. Įveskite savo OpenRouter API raktą šoninėje juostoje

5. Užpildykite formą ir spauskite "Generuoti mankštos planą"

## Reikalavimai

- Python 3.8+
- OpenRouter API raktas (galite gauti iš https://openrouter.ai/)
- Streamlit
- Requests biblioteka

## Funkcijos

- ✅ Intuityvus vartotojo sąsaja
- ✅ Personalizuotas mankštos planas
- ✅ AI generuojamas turinys lietuvių kalba
- ✅ Galimybė atsisiųsti planą
- ✅ Pritaikyta skirtingiems tikslams ir laikui
testas destytojui
