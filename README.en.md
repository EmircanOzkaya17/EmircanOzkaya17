<p align="right">
  <a href="https://github.com/EmircanOzkaya17"><img src="https://img.shields.io/badge/TR-59636e?style=for-the-badge" alt="Türkçe oku"></a>
  <a href="https://github.com/EmircanOzkaya17/EmircanOzkaya17/blob/main/README.en.md"><img src="https://img.shields.io/badge/EN-8250df?style=for-the-badge" alt="English (selected)"></a>
</p>

# Hi, I'm Emircan Özkaya 👋

**I'm a computer engineering student at Fırat University, working on computer vision and deep learning.**

I build systems that turn camera footage into useful decisions: a tracker that notices when someone walks away from their bag, an app that tells rotten fruit from fresh in a phone photo, and an experiment that measures whether a preprocessing step really helps on medical images. Once a model is trained, I test the results, state their limits openly and, whenever I can, turn the model into a working application.

[Projects](#featured-projects) · [Tech stack](#tech-stack) · [Other work](#other-work) · [Get in touch](#get-in-touch)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EmircanOzkaya17/EmircanOzkaya17/main/assets/katki-koyu-en.svg">
  <img src="https://raw.githubusercontent.com/EmircanOzkaya17/EmircanOzkaya17/main/assets/katki-acik-en.svg" alt="My GitHub contributions in the last year: a detection box finds and labels each active day in turn" width="100%">
</picture>

<p align="center"><sub>An object detector roaming my contribution graph. It refreshes itself every day; <a href="https://github.com/EmircanOzkaya17/EmircanOzkaya17/blob/main/scripts/katki_animasyonu.py">here's the code</a>.</sub></p>

---

## Featured projects

The project repositories below are documented in Turkish.

### 🔬 [Glare removal in endoscopy images](https://github.com/EmircanOzkaya17/kvasir-specular-reflection-study)

**Does removing light reflections from endoscopy images improve classification?**

**Result:** With well-tuned models, there was no significant difference. Model choice and hyperparameter tuning mattered more than removing glare. The highest test macro-F1 was 95.3% (ConvNeXt V2-Tiny).

<p align="center">
  <a href="https://github.com/EmircanOzkaya17/kvasir-specular-reflection-study">
    <img src="https://raw.githubusercontent.com/EmircanOzkaya17/kvasir-specular-reflection-study/main/analysis/figures/01_test_macro_f1_ga.png" alt="Test macro-F1 scores with 95 percent confidence intervals for three architectures under four experimental conditions" width="820">
  </a>
</p>

<details>
<summary><b>How did I set up the experiment?</b></summary>
<br>

I ran a controlled experiment on Kvasir v2, a dataset of 8,000 images: 3 architectures (ResNet-18, ConvNeXt V2, DeiT III), original and glare-removed data, and fixed and Optuna-tuned hyperparameters, for 12 training runs in total. I compared the results using bootstrap confidence intervals and McNemar tests with Holm correction.

</details>

`PyTorch` `timm` `Optuna` `scikit-learn` `SciPy` `OpenCV`

### 🎒 [Forgotten item detection](https://github.com/EmircanOzkaya17/Lost-Item-Detection)

**Matches every item in a video to its owner and raises an alert when the owner walks away and leaves it behind.**

<p align="center">
  <a href="https://github.com/EmircanOzkaya17/Lost-Item-Detection">
    <img src="https://raw.githubusercontent.com/EmircanOzkaya17/Lost-Item-Detection/main/docs/images/03_unutulan_esya_uyarisi.png" alt="System output: a red backpack left beside a bench is marked LOST, with a warning panel at the top" width="820">
  </a>
</p>

<details>
<summary><b>How does it work?</b></summary>
<br>

YOLO11 finds people and items, BoT-SORT tracks them from frame to frame, and OSNet re-identifies people. An item is assigned to the person who spends the most time near it, not to whoever happens to be closest at that moment, so passers-by are not mistaken for owners. Distances are measured in approximate metres instead of pixels, which lets the thresholds adapt to different cameras and resolutions.

</details>

`YOLO11` `BoT-SORT` `OSNet` `PyTorch` `OpenCV`

### 🍎 [FreshCheck: is this fruit fresh or rotten?](https://github.com/EmircanOzkaya17/Classification-of-Fresh-and-Rotten-Fruits)

**A web app that identifies a fruit from a phone photo and tells you whether it is fresh.**

**Result:** On a test set of 900 images, accuracy was 98.8% for ResNet-18 and 98.7% for EfficientNet-B0. Because the dataset contains similar-looking shots, these figures are optimistic compared with real-world use.

<p align="center">
  <a href="https://github.com/EmircanOzkaya17/Classification-of-Fresh-and-Rotten-Fruits">
    <img src="https://raw.githubusercontent.com/EmircanOzkaya17/Classification-of-Fresh-and-Rotten-Fruits/main/docs/gradcam_ornekler.jpg" alt="Grad-CAM examples: the regions the models focus on in rotten and fresh fruit" width="640">
  </a>
</p>

<details>
<summary><b>How did I train and examine the models?</b></summary>
<br>

I trained EfficientNet-B0 and ResNet-18 on six kinds of fruit, exported them to ONNX and served them with FastAPI. I used Grad-CAM to see where the models look when they decide: on rotten fruit, attention gathers on spots, mould and darkened areas.

</details>

`PyTorch` `ONNX Runtime` `FastAPI` `Docker` `pytest`

### 🚐 [VIP van detection and licence plate reading](https://github.com/EmircanOzkaya17/Vip-Van-Pipeline)

**Finds VIP vans in a video stream, tracks them and reads their licence plates.**

```mermaid
flowchart LR
    A[Video or<br/>camera] --> B[Vehicle detection<br/>and tracking<br/>YOLO11 + BoT-SORT]
    B --> C[Vehicle type<br/>OpenCLIP]
    C --> D[Plate detection<br/>and reading<br/>OpenCV DNN]
    D --> E[Character voting<br/>across frames]
    E --> F[Video, CSV and<br/>summary table]
```

<details>
<summary><b>How are the plates read?</b></summary>
<br>

The vehicle type comes from zero-shot classification, which needs no extra training. The plate is read in several frames and the results are put to a vote character by character, which reduces the effect of misreadings in any single frame.

</details>

`YOLO11` `OpenCLIP` `OpenCV DNN` `fast-plate-ocr`

### 💬 [Personalized AI chatbot](https://github.com/EmircanOzkaya17/Personalized-Chatbot)

**A chatbot that knows its user and remembers their preferences in later conversations.**

<p align="center">
  <a href="https://github.com/EmircanOzkaya17/Personalized-Chatbot">
    <img src="https://raw.githubusercontent.com/EmircanOzkaya17/Personalized-Chatbot/main/docs/sohbet-ekrani.png" alt="Chatbot interface: user profile and memory on the left, conversation on the right" width="720">
  </a>
</p>

<details>
<summary><b>How does it remember you?</b></summary>
<br>

A beginner developer and an experienced data scientist get answers of different depth to the same question. The bot picks up lasting preferences such as "keep your answers shorter from now on" from the conversation, and users can view and delete these records in the interface. I built it as an internship project.

</details>

`Google Gemini API` `Streamlit` `SQLite`

---

## Tech stack

| Area | Tools |
|---|---|
| **Languages** | ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![C#](https://img.shields.io/badge/C%23-512BD4?logo=dotnet&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black) |
| **Deep learning** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white) ![timm](https://img.shields.io/badge/timm-FFD21E?logo=huggingface&logoColor=black) ![Optuna](https://img.shields.io/badge/Optuna-1F4E9E?logo=optuna&logoColor=white) ![ONNX](https://img.shields.io/badge/ONNX-005CED?logo=onnx&logoColor=white) |
| **Computer vision** | ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white) ![YOLO11](https://img.shields.io/badge/YOLO11-111F68?logo=ultralytics&logoColor=white) ![OpenCLIP](https://img.shields.io/badge/OpenCLIP-6E40C9) |
| **Data analysis** | ![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white) ![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) |
| **Applications** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white) ![Gemini API](https://img.shields.io/badge/Gemini_API-8E75B2?logo=googlegemini&logoColor=white) |
| **Testing and deployment** | ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white) |

## Other work

- **[OpenCV_Work](https://github.com/EmircanOzkaya17/OpenCV_Work):** Seven hands-on OpenCV examples, from basic image operations to object counting.
- **[Bus-Ticket-Reservation-System](https://github.com/EmircanOzkaya17/Bus-Ticket-Reservation-System):** A C# desktop app for booking bus tickets, with trip and seat selection.

## Get in touch

If you have a question, a suggestion or an idea for working together, feel free to open an issue in the relevant repository.

<!--
Bağlantılarını ekledikten sonra bu yorum işaretlerini kaldır:

[LinkedIn](https://www.linkedin.com/in/KULLANICI-ADIN) · [Email](mailto:ADRESIN)
-->
