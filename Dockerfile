# hangi temel imajı kullanacağımızı seçelim
# python 3.11 kullanalım
FROM python:3.11-slim

# container içinde çalışma klasörünü belirle
WORKDIR /app

# requirement txt kurulsun diye 
COPY requirements.txt .

# gerekli python kütüphanelerinin kurulumunu yap
RUN pip install --no-cache-dir -r requirements.txt

# projedeki diğer dosyaları container içine kopyalıyoruz
COPY . .

# container ayağa kalkınca hangi komut çalışsın onu söylüyoruz
# fastapi uvicorn ile 8000 de çalışsın
# 0.0.0.0 yazmamızın sebebi ise container dışından erişilebilir olması 
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]