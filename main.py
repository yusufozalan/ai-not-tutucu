import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

import database
import ai_service

app = FastAPI(title="AI Destekli Not Defteri", version="1.0.0")

# --- KLASÖR VE STATİK DOSYA AYARLARI ---
if not os.path.exists("static"):
    os.makedirs("static")

# Statik dosyaları (CSS, JS) dışarı açar
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
def startup():
    """Uygulama başlarken veritabanı tablolarını hazırlar."""
    database.tabloları_olustur()

# --- ANA SAYFA (FRONTEND) ---
@app.get("/", include_in_schema=False)
def ana_sayfa():
    """Tarayıcıdan girildiğinde arayüzü (HTML) gösterir."""
    return FileResponse("static/index.html")

# --- API ENDPOINT'LERİ ---

@app.get("/notlar", tags=["Not İşlemleri"])
def tum_notlari_getir():
    """Veritabanındaki tüm notları liste olarak döner."""
    try:
        veriler = database.tum_notları_getir()
        return {"notlar": veriler}
    except Exception as e:
        print(f"Listeleme hatası: {e}")
        raise HTTPException(status_code=500, detail="Notlar getirilirken hata oluştu.")

@app.post("/not-ekle", tags=["Not İşlemleri"])
def yeni_not_ekle(baslik: str, icerik: str):
    """Notu AI ile özetler ve veritabanına kaydeder."""
    # AI özetini al
    ozet = ai_service.notu_ozetle(icerik)
    
    try:
        not_id = database.not_ekle(baslik, icerik, ozet)
        return {
            "durum": "başarılı",
            "not_id": not_id,
            "ai_ozeti": ozet
        }
    except Exception as e:
        print(f"Ekleme hatası: {e}")
        raise HTTPException(status_code=500, detail="Veritabanına kayıt yapılamadı.")

@app.delete("/not-sil/{not_id}", tags=["Not İşlemleri"])
def not_sil(not_id: int):
    """Belirtilen ID'ye sahip notu siler."""
    if database.not_sil(not_id):
        return {"mesaj": "Not başarıyla silindi."}
    raise HTTPException(status_code=404, detail="Not bulunamadı veya silinemedi.")