import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Groq istemcisini başlat
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def notu_ozetle(icerik):
    """Groq kullanarak Llama 3 modeli ile ışık hızında özet çıkarır."""
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile", 
            messages=[
                {
                    "role": "system",
                    "content": "Sen bir özetleme asistanısın. Sana verilen notu sadece bir cümleyle Türkçe olarak özetle."
                },
                {
                    "role": "user",
                    "content": icerik
                }
            ],
            temperature=0.5,
            max_tokens=100
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        print(f"--- GROQ HATASI ---: {e}")
        return f"[Simüle Özet]: {icerik[:50]}..."