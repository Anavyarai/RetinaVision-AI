# 🩺 RetinaVision AI

![Python](https://img.shields.io/badge/Python-3.10-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-2.x-red)
![License](https://img.shields.io/badge/License-MIT-green)

**AI-Assisted Diabetic Retinopathy Screening — Clinical Decision Support Platform**

RetinaVision AI is a desktop application that screens retinal fundus images for
diabetic retinopathy (DR) severity using a fine-tuned ResNet152 classifier. It
provides a simple login-gated GUI, runs inference on a single uploaded image,
and returns a severity grade with confidence scores and a clinical follow-up
recommendation.


## Features

- 🔐 **User login/registration** backed by a MySQL database
- 🖼️ **Single-image screening** — upload a retinal scan, get an instant prediction
- 📊 **5-class severity grading** — No DR, Mild, Moderate, Severe, Proliferative DR
- 📄 **PDF clinical report export** — downloadable, shareable screening report
- 🩻 AI prediction visualization with retinal image display
- 🖼️ Retinal image visualization

## Screenshots

| Login Interface | Clinical Screening Report | Generated PDF Report |
|---|---|---|
| ![login](assets/login.png) | ![prediction](assets/prediction-dialog.png) | ![report](assets/pdf-report.png)

## How It Works

1. User logs in (or registers) through the Tkinter GUI.
2. User selects a retinal fundus image from disk.
3. The image is preprocessed (resized to 224×224, normalized with ImageNet stats)
   and passed through a ResNet152 model fine-tuned on the
   [APTOS 2019 Blindness Detection](https://www.kaggle.com/c/aptos2019-blindness-detection) dataset.
4. The model outputs a severity class, confidence score, and full probability
   distribution across all 5 classes.
5. Results are shown in-app and can be exported as a PDF report.

See [MODEL_CARD.md](MODEL_CARD.md) for architecture, training, and evaluation details.

## Tech Stack

- **Model:** PyTorch, Torchvision, ResNet152
- **GUI:** Tkinter
- **Database:** MySQL
- **Reporting:** ReportLab
- **Visualization:** Matplotlib, Pillow
- **Configuration:** python-dotenv

## Getting Started

### Prerequisites

- Python 3.9+
- MySQL server running locally
- A trained model checkpoint (`classifier.pt`) — see [MODEL_CARD.md](MODEL_CARD.md)

### Installation

```bash
git clone https://github.com/Anavyarai/RetinaVision-AI.git
cd RetinaVision-AI
pip install -r requirements.txt
```

## Model Weights

The trained model (`classifier.pt`) is **not included** in this repository because GitHub does not allow files larger than 100 MB.

Download the model here:
 
**Download Model:** [Google Drive](https://drive.google.com/file/d/1C7PV833LYSgiGA1lphpDg1lETlNsA4PS/view?usp=sharing)

After downloading, place the file in the project root:

```text
RetinaVision-AI/
├── classifier.pt
├── blindness.py
├── model.py
├── pdf_report.py
```

### Configuration

Create a `.env` file in the project root (do not commit this file):

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password_here
DB_NAME=batch_db_new
```

### Set up the database

```sql
CREATE DATABASE batch_db_new;
USE batch_db_new;
CREATE TABLE THEGREAT (
    USERNAME VARCHAR(255) PRIMARY KEY,
    PASSWORD VARCHAR(255),
    PREDICT VARCHAR(50)
);
```

### Run the app

```bash
python blindness.py
```


## Project Structure

```
RetinaVision-AI/
├── classifier.pt
├── sampleimages/
├── reports/
├── blindness.py        # Tkinter GUI application (entry point)
├── model.py             # Model loading + inference logic
├── pdf_report.py         # PDF clinical report generation
├── batch_predict.py      # CLI batch screening tool
├── MODEL_CARD.md         # Model architecture, data, metrics, limitations
├── requirements.txt
└── assets/               # Screenshots, demo GIF
```

## ⚠️ Disclaimer

This project is a research/portfolio prototype. It is **not a certified medical
device** and predictions should never be used as a substitute for professional
diagnosis by a qualified ophthalmologist.

## Acknowledgements

This project builds upon the open-source project **Retinal_blindness_detection_Pytorch** by Sourav Saha.

The original project provided the baseline deep learning model and inference pipeline.

RetinaVision AI extends the original work with:

- Redesigned desktop interface
- MySQL-backed authentication
- AI-assisted clinical screening workflow
- Confidence estimation and probability reporting
- Automated PDF clinical report generation
- Improved documentation and deployment

## License

This project is released under the MIT License.
See the LICENSE file for details.
