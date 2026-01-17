# Firefly Algorithm Optimization Simulator 🚀

![Project Screenshot](https://hizliresim.com/o9yyaxo)

Bu proje, **Ateş Böceği Algoritması (Firefly Algorithm)** kullanılarak global optimizasyon problemlerinin çözümünü web tabanlı ve interaktif olarak simüle eden bir projedir.

## 🎯 Proje Hakkında

Bu çalışma, meta-sezgisel bir algoritma olan Firefly Algorithm'in çalışma prensiplerini görselleştirmek amacıyla geliştirilmiştir. Kullanıcılar farklı parametreleri değiştirerek algoritmanın zorlu test fonksiyonları (Rastrigin, Ackley, Sphere) üzerindeki performansını analiz edebilirler.

### ✨ Temel Özellikler

- **Web Tabanlı Arayüz:** Flask ve Bootstrap ile modern dashboard tasarımı.
- **3D Görselleştirme:** Plotly.js ile fonksiyon yüzeylerinin 3 boyutlu analizi.
- **Gerçek Zamanlı Simülasyon:** Ateş böceklerinin hareketinin anlık izlenmesi.
- **Zorlu Test Fonksiyonları:** Sphere, Rastrigin ve Ackley fonksiyon desteği.
- **Yakınsama Grafiği:** Algoritma başarısının canlı grafik ile takibi.

## 📂 Proje İçeriği

- `app.py`: Flask sunucu ve API kodları.
- `firefly_algorithm.py`: Algoritmanın matematiksel motoru.
- `templates/index.html`: Modern Dashboard arayüzü.
- `presentation/`: **Proje ile ilgili detaylı sunum dosyası buradadır.**

## 🛠️ Kurulum ve Çalıştırma

Projenin bilgisayarınızda çalışması için Python yüklü olmalıdır.

1. **Repoyu klonlayın:**

   ```bash
   git clone [https://github.com/KULLANICI_ADIN/REPO_ADIN.git](https://github.com/KULLANICI_ADIN/REPO_ADIN.git)
   cd Firefly-Optimization-Project

   ```

2. **Gerekli kütüphaneleri yükleyin:**
   pip install -r requirements.txt

3. **Uygulamayı çalıştırın:**
   python app.py

4. **Tarayıcıda açın:**
   Adres çubuğuna http://127.0.0.1:5000 yazın.
