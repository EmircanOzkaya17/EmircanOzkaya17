<p align="right">
  <a href="https://github.com/EmircanOzkaya17"><img src="https://img.shields.io/badge/TR-8250df?style=for-the-badge" alt="Türkçe (seçili)"></a>
  <a href="https://github.com/EmircanOzkaya17/EmircanOzkaya17/blob/main/README.en.md"><img src="https://img.shields.io/badge/EN-59636e?style=for-the-badge" alt="Read in English"></a>
</p>

# Merhaba, ben Emircan Özkaya 👋

**Fırat Üniversitesi'nde bilgisayar mühendisliği öğrencisiyim. Bilgisayarlı görü ve derin öğrenme üzerine çalışıyorum.**

Kameradan gelen görüntüyü işe yarar bir karara çeviren sistemler geliştiriyorum: sahibinin geride bıraktığı çantayı fark eden bir takip sistemi, çürük meyveyi telefon fotoğrafından ayırt eden bir uygulama, tıbbi görüntülerde bir ön işleme adımının gerçekten işe yarayıp yaramadığını ölçen bir deney. Modeli eğittikten sonra sonucu test ediyor, sınırlarını açıkça yazıyor ve mümkün olduğunda çalışan bir uygulamaya dönüştürüyorum.

[Projeler](#öne-çıkan-projeler) · [Teknolojiler](#kullandığım-teknolojiler) · [Diğer çalışmalar](#diğer-çalışmalar) · [Bana ulaş](#bana-ulaş)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EmircanOzkaya17/EmircanOzkaya17/main/assets/katki-koyu.svg">
  <img src="https://raw.githubusercontent.com/EmircanOzkaya17/EmircanOzkaya17/main/assets/katki-acik.svg" alt="Son bir yıldaki GitHub katkılarım: bir tespit kutusu katkı yaptığım günleri sırayla yakalayıp etiketliyor" width="100%">
</picture>

<p align="center"><sub>Katkı tablomun üzerinde gezen bir nesne dedektörü. Her gün kendini yeniler; <a href="https://github.com/EmircanOzkaya17/EmircanOzkaya17/blob/main/scripts/katki_animasyonu.py">kodu burada</a>.</sub></p>

---

## Öne çıkan projeler

### 🔬 [Endoskopi görüntülerinde parlama giderme](https://github.com/EmircanOzkaya17/kvasir-specular-reflection-study)

**Endoskopi görüntülerindeki ışık yansımalarını silmek, sınıflandırma başarımını artırır mı?**

**Sonuç:** İyi ayarlanmış modellerde anlamlı bir fark çıkmadı. Model seçimi ve hiperparametre ayarı, parlama gidermekten daha belirleyici oldu. En yüksek test macro-F1 değeri %95,3 (ConvNeXt V2-Tiny).

<p align="center">
  <a href="https://github.com/EmircanOzkaya17/kvasir-specular-reflection-study">
    <img src="https://raw.githubusercontent.com/EmircanOzkaya17/kvasir-specular-reflection-study/main/analysis/figures/01_test_macro_f1_ga.png" alt="Üç mimarinin dört deney koşulundaki test macro-F1 değerleri ve yüzde 95 güven aralıkları" width="820">
  </a>
</p>

<details>
<summary><b>Deneyi nasıl kurdum?</b></summary>
<br>

8.000 görüntülük Kvasir v2 veri setiyle kontrollü bir deney kurdum: 3 mimari (ResNet-18, ConvNeXt V2, DeiT III), işlenmiş ve işlenmemiş veri, sabit ve Optuna ile aranmış hiperparametreler, toplam 12 eğitim. Farkları bootstrap güven aralıkları ve Holm düzeltmeli McNemar testiyle değerlendirdim.

</details>

`PyTorch` `timm` `Optuna` `scikit-learn` `SciPy` `OpenCV`

### 🎒 [Unutulan eşya tespiti](https://github.com/EmircanOzkaya17/Lost-Item-Detection)

**Videodaki her eşyayı sahibiyle eşleştirir, sahibi uzaklaşıp eşyayı geride bırakınca uyarı verir.**

<p align="center">
  <a href="https://github.com/EmircanOzkaya17/Lost-Item-Detection">
    <img src="https://raw.githubusercontent.com/EmircanOzkaya17/Lost-Item-Detection/main/docs/images/03_unutulan_esya_uyarisi.png" alt="Sistemin çıktısı: bankın yanında kalan kırmızı çanta LOST olarak işaretlenmiş, üstte uyarı paneli görünüyor" width="820">
  </a>
</p>

<details>
<summary><b>Nasıl çalışıyor?</b></summary>
<br>

YOLO11 kişileri ve eşyaları bulur, BoT-SORT kareler arasında takip eder, OSNet kişileri yeniden tanır. Bir eşya o an en yakındaki kişiye değil, zaman içinde yanında en çok bulunan kişiye atanır; böylece yoldan geçenler sahip sayılmaz. Mesafeler piksel yerine yaklaşık metreyle ölçüldüğü için eşikler farklı kamera ve çözünürlüklere uyum sağlar.

</details>

`YOLO11` `BoT-SORT` `OSNet` `PyTorch` `OpenCV`

### 🍎 [FreshCheck: meyve taze mi, çürük mü?](https://github.com/EmircanOzkaya17/Classification-of-Fresh-and-Rotten-Fruits)

**Telefonla çekilen fotoğraftan meyvenin türünü ve taze olup olmadığını söyleyen web uygulaması.**

**Sonuç:** 900 görsellik test setinde doğruluk ResNet-18 için %98,8, EfficientNet-B0 için %98,7. Veri setinde birbirine benzeyen kareler bulunduğu için bu değerler gerçek kullanıma göre iyimserdir.

<p align="center">
  <a href="https://github.com/EmircanOzkaya17/Classification-of-Fresh-and-Rotten-Fruits">
    <img src="https://raw.githubusercontent.com/EmircanOzkaya17/Classification-of-Fresh-and-Rotten-Fruits/main/docs/gradcam_ornekler.jpg" alt="Grad-CAM örnekleri: modellerin çürük ve taze meyvelerde odaklandığı bölgeler" width="640">
  </a>
</p>

<details>
<summary><b>Modelleri nasıl eğittim ve inceledim?</b></summary>
<br>

Altı meyve için EfficientNet-B0 ve ResNet-18 modellerini eğittim, ONNX'e aktardım ve FastAPI ile sundum. Modellerin karar verirken nereye baktığını Grad-CAM ile inceledim: çürük örneklerde dikkat leke, küf ve kararmış bölgelerde toplanıyor.

</details>

`PyTorch` `ONNX Runtime` `FastAPI` `Docker` `pytest`

### 🚐 [VIP van tespiti ve plaka okuma](https://github.com/EmircanOzkaya17/Vip-Van-Pipeline)

**Video akışındaki VIP vanları bulur, takip eder ve plakasını okur.**

```mermaid
flowchart LR
    A[Video veya<br/>kamera] --> B[Araç tespiti<br/>ve takip<br/>YOLO11 + BoT-SORT]
    B --> C[Araç tipi<br/>OpenCLIP]
    C --> D[Plaka tespiti<br/>ve okuma<br/>OpenCV DNN]
    D --> E[Kareler arası<br/>karakter oylaması]
    E --> F[Video, CSV<br/>ve özet tablo]
```

<details>
<summary><b>Plaka nasıl okunuyor?</b></summary>
<br>

Araç tipi, ek eğitim gerektirmeyen sıfır atışlı (zero-shot) sınıflandırmayla belirlenir. Plaka birden çok karede okunur ve sonuçlar karakter karakter oylanır; bu, tek karedeki okuma hatalarının etkisini azaltır.

</details>

`YOLO11` `OpenCLIP` `OpenCV DNN` `fast-plate-ocr`

### 💬 [Kişiselleştirilmiş AI chatbot](https://github.com/EmircanOzkaya17/Personalized-Chatbot)

**Kullanıcısını tanıyan ve tercihlerini sonraki sohbetlerde de hatırlayan sohbet botu.**

<p align="center">
  <a href="https://github.com/EmircanOzkaya17/Personalized-Chatbot">
    <img src="https://raw.githubusercontent.com/EmircanOzkaya17/Personalized-Chatbot/main/docs/sohbet-ekrani.png" alt="Chatbot arayüzü: solda kullanıcı profili ve hafıza bölümü, sağda sohbet" width="720">
  </a>
</p>

<details>
<summary><b>Seni nasıl hatırlıyor?</b></summary>
<br>

Aynı soruya yeni başlayan bir geliştiriciyle deneyimli bir veri bilimci farklı derinlikte cevap alır. Bot, "bundan sonra daha kısa cevap ver" gibi kalıcı tercihleri konuşmadan kendisi çıkarır; kullanıcı bu kayıtları arayüzden görebilir ve silebilir. Staj projesi olarak geliştirdim.

</details>

`Google Gemini API` `Streamlit` `SQLite`

---

## Kullandığım teknolojiler

| Alan | Araçlar |
|---|---|
| **Diller** | ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![C#](https://img.shields.io/badge/C%23-512BD4?logo=dotnet&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black) |
| **Derin öğrenme** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white) ![timm](https://img.shields.io/badge/timm-FFD21E?logo=huggingface&logoColor=black) ![Optuna](https://img.shields.io/badge/Optuna-1F4E9E?logo=optuna&logoColor=white) ![ONNX](https://img.shields.io/badge/ONNX-005CED?logo=onnx&logoColor=white) |
| **Bilgisayarlı görü** | ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white) ![YOLO11](https://img.shields.io/badge/YOLO11-111F68?logo=ultralytics&logoColor=white) ![OpenCLIP](https://img.shields.io/badge/OpenCLIP-6E40C9) |
| **Veri analizi** | ![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white) ![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) |
| **Uygulama** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white) ![Gemini API](https://img.shields.io/badge/Gemini_API-8E75B2?logo=googlegemini&logoColor=white) |
| **Test ve dağıtım** | ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white) |

## Diğer çalışmalar

- **[OpenCV_Work](https://github.com/EmircanOzkaya17/OpenCV_Work):** Temel görüntü işlemlerinden nesne saymaya uzanan yedi uygulamalı OpenCV örneği.
- **[Bus-Ticket-Reservation-System](https://github.com/EmircanOzkaya17/Bus-Ticket-Reservation-System):** Sefer ve koltuk seçimi yapılabilen C# masaüstü otobüs bileti uygulaması.

## Bana ulaş

Projelerimle ilgili soru, öneri veya iş birliği fikrin varsa ilgili depoda bir issue açabilirsin.

<!--
Bağlantılarını ekledikten sonra bu yorum işaretlerini kaldır:

[LinkedIn](https://www.linkedin.com/in/KULLANICI-ADIN) · [E-posta](mailto:ADRESIN)
-->
