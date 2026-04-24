#3. Adım

#pip install fastapi uvicorn

from fastapi import FastAPI
from pydantic import BaseModel

#Endpoint nesnesi oluşturuyoruz.
app = FastAPI()

#Gelecek öğrenmek talebine göre sunulan eğitim içeriğimizi oluşturalım.
ROADMAPS = {
    "yapay_zeka": [
        "Python Temelleri",
        "Veri Analizi",
        "Makine Öğrenmesi",
        "Model Değerlendirme",
        "Mini Projeler"
    ],
    "derin_ogrenme": [
        "Python ve Numpy",
        "Yapay Sinir Ağları",
        "CNN",
        "RNN ve LSTM",
        "Derin Öğrenme Projeleri"
    ],
    "nlp":[
        "Metin Ön İşleme",
        "Word Embeding",
        "RNN ve LSTM ile NLP",
        "Transformer",
        "RAG ve Chatbot Projeleri"
    ]
}

#Endpointimizin input modelini tanımlayalım

class RoadMapRequest(BaseModel):
    alan:str

#yazılımın çalıştığının ilk kontrolü için

@app.get("/")

def home():
    return {
        "Mesage": "Alan Seçimi ve Yol Haritası Belirleme ",
        "Durum": "Sistem Başlatıldı."
    }

#post endpointimizi yazalım
@app.post("/roadmap")
def get_roadmap(data:RoadMapRequest):
    secim = data.alan.lower() 

    if secim not in ROADMAPS: #Eğer seçim roadmap içinde değilse
        return {
            "error": "Geçersiz Seçim"
        }
    return{ #eğer seçim roadmap içinde ise git bize ilgili getir.
        "alan":secim,
        "adimlar": ROADMAPS[secim]
    }

#requirements.txt indireceğimiz kütüphane isimlerini yazıp pip install -r reguirements.txt koduyla kurabiliyoruz.
