# Students Performance in Exams — Regression

A machine learning project that predicts student math exam scores based on demographic and academic background features using a Random Forest model, with a Streamlit web application for score prediction.

---

## English

### About

This project trains a Random Forest regression model on the Students Performance in Exams dataset to predict a student's math score from inputs such as gender, race/ethnicity, parental education level, lunch type, and test preparation course completion. The trained model is served through a Streamlit web app for interactive score predictions.

### Features

- Regression: predicts math exam score (0–100)
- Input features: gender, race/ethnicity (groups A–E), parental level of education, lunch type, test preparation course
- Random Forest regressor (`model.pkl`)
- Streamlit web app for student performance prediction

### Dataset

**Source:** [Kaggle — Students Performance in Exams](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)

| File | Size | Status |
|---|---|---|
| `StudentsPerformance.csv` | 72 KB | ✅ Included |

1,000 student records with 7 features and three score targets (math, reading, writing). Model predicts math score.

### Model Architecture / Tech Stack

```
Student Background Features (5 categorical features)
→ One-Hot Encoding
→ Random Forest Regressor
→ Math Score (0–100)
```

**Tech Stack:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Enter student demographic information in the Streamlit app to receive a predicted math exam score.

### Requirements

```
pandas
numpy
scikit-learn
streamlit
joblib
```

---

## Türkçe

### Hakkında

Bu proje, cinsiyet, ırk/etnik köken, ebeveyn eğitim düzeyi, öğle yemeği türü ve sınav hazırlık kursu tamamlama gibi girdilerden bir öğrencinin matematik puanını tahmin etmek için Sınav Öğrenci Performansı veri seti üzerinde Rastgele Orman regresyon modeli eğitir.

### Özellikler

- Regresyon: matematik sınavı puanı tahmini (0–100)
- Giriş özellikleri: cinsiyet, ırk/etnik köken (A–E grupları), ebeveyn eğitim düzeyi, öğle yemeği türü, sınav hazırlık kursu
- Rastgele Orman regresörü (`model.pkl`)
- Öğrenci performansı tahmini için Streamlit web uygulaması

### Veri Seti

**Kaynak:** [Kaggle — Sınavlarda Öğrenci Performansı](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)

| Dosya | Boyut | Durum |
|---|---|---|
| `StudentsPerformance.csv` | 72 KB | ✅ Dahil |

7 özellik ve üç puan hedefiyle (matematik, okuma, yazma) 1.000 öğrenci kaydı. Model matematik puanını tahmin eder.

### Model Mimarisi / Teknoloji Yığını

```
Öğrenci Arka Plan Özellikleri (5 kategorik özellik)
→ Tek Sıcak Kodlama
→ Rastgele Orman Regresörü
→ Matematik Puanı (0–100)
```

**Teknoloji Yığını:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit uygulamasına öğrencinin demografik bilgilerini girerek tahmini matematik sınavı puanını alın.

### Gereksinimler

```
pandas
numpy
scikit-learn
streamlit
joblib
```
