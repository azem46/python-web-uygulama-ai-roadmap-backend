1 Ön Hazırlık:
*python
*vc code
*git kurulu olmalı
*github hesabınız olamalı
*github hesabım https://github.com/azem46
*docker desktop kurulu olmalı

2.backhand repo (klasör yapımız)
ai-roadmap-backhand/
    main.py (endpoint tanımla)
    requirements.txt (kütüphanelerimiz ve versiyonları olacak.)
    DockerFile
     .dockerignore
     .gitignore
    readme.md

Dosyalarımızı elle isimlendirerek ekledik


3. Backend kodları ve lokal çalıştırma
    pip install -r reguirements.txt
    uvicorn main:app --reload
4. Backend dockerfile ile docker ile localde çalıştırma
    docker build -t ai-roadmap-backend .
    docker run -p 8000:8000 ai-roadmap-backend

5. github push
    repo: python-web-uygulama-ai-roadmap-backend
6. Render cloud deploy


