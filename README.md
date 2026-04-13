# ControlX Engine - Dinamik Sistem Analiz Platformu

Bu proje, kontrol sistemleri analizi için geliştirilmiş profesyonel bir Dashboard uygulamasıdır. Hem geliştirme (dev) modunda çalıştırılabilir hem de tek bir uygulama (.exe / .app) dosyasına dönüştürülebilir.

## 🚀 Hızlı Başlatma (Geliştirme Modu)

Uygulamayı tüm özellikleri ve canlı güncelleme desteğiyle çalıştırmak için:

1.  **Bağımlılıkları Kurun**:
    ```bash
    ./venv/bin/pip install -r requirements.txt
    cd frontend && npm install && cd ..
    ```

2.  **Uygulamayı Başlatın**:
    ```bash
    python run_product.py
    ```
    - **Arayüz**: [http://localhost:5173](http://localhost:5173) adresinden erişebilirsiniz.

---

## 📦 Kendi İşletim Sisteminiz İçin Uygulama Oluşturma (Executable)

Projeyi Windows (.exe), Mac (.app) veya Linux için tek bir çalıştırılabilir dosya haline getirmek isterseniz, ilgili işletim sisteminde şu komutu çalıştırın:

```bash
python build_app.py
```

- **Sonuç**: Derleme bittiğinde `dist/` klasörü içinde **ControlX** isimli çalıştırılabilir dosyanız hazır olacaktır.
- **Not**: Windows için derleme yapıyorsanız Windows üzerinde, Mac için Mac üzerinde bu komutu çalıştırmanız gerekir.

---

## 🛠 Kullanım Notları
- **Sliderlar**: Parametreleri gerçek zamanlı değiştirmek için sol menüdeki sürgüleri kullanın.
- **Animasyon**: Damper veya Devre animasyonunu başlatmak için "Play" butonuna basın.
- **Doğrulama**: Sağ üstteki sekmelerden Mekanik ve Elektriksel sistemler arasında geçiş yapabilirsiniz.

*Geliştirici: [EtHeGeM](https://github.com/EtHeGeM)*
