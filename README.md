# Aerospace Surface Defect Detection CNN Project

## Introduction
This project implements a complete pipeline for aerospace surface defect detection using Convolutional Neural Networks (CNNs) built with PyTorch. The trained models are deployed through a Django web application, providing an interactive interface for uploading images and viewing defect predictions. This end-to-end solution covers dataset preparation, model training, evaluation, export, and deployment.

## Features
- Comprehensive training and evaluation scripts for defect detection models  
- Export models for efficient inference in production  
- Django-based web application for image upload and real-time prediction  
- Modular and well-structured codebase separating machine learning and web components  
- Easy-to-follow setup and usage instructions  

## Folder Structure
```
Computer Vision/
├── ml/
│   ├── data/
│   ├── models/
│   ├── notebooks/
│   ├── requirements.txt
│   └── train.py
├── webapp/
│   ├── manage.py
│   ├── requirements.txt
│   ├── webapp/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   └── app/
│       ├── __init__.py
│       ├── admin.py
│       ├── apps.py
│       ├── migrations/
│       ├── models.py
│       ├── tests.py
│       ├── views.py
│       └── templates/
└── README.md
```

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/SANK-0311/Aerospace-Surface-Defect-Detection-CNN-PyTorch-Django.git
cd "Computer Vision"
```

### 2. Python Virtual Environments
It is recommended to use Python 3.8+ and virtual environments for isolation.

#### For Machine Learning (`ml/`)
```bash
cd ml
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### For Web Application (`webapp/`)
```bash
cd ../webapp
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

### 1. Dataset Preparation & Training
- Organize your dataset inside `ml/data/` following the required structure (e.g., `train/` and `val/` folders).  
- Configure hyperparameters and paths in `ml/train.py` as needed.  
- Run the training script:
  ```bash
  cd ml
  python train.py
  ```
- Trained models will be saved in `ml/models/`.

### 2. Export Model
- After training, export your model for inference (e.g., `.pth` or `.onnx` formats).  
- Exported models should be saved under `ml/models/` for easy access.

### 3. Running Inference
- Use provided inference scripts or notebooks in `ml/` to test your trained model on new images.  
- Example command:
  ```bash
  python inference.py --image path/to/image.jpg --model models/best_model.pth
  ```

### 4. Django Web Application
- Ensure your exported model is accessible to the webapp (copy it to an appropriate directory if necessary).  
- Start the Django server:
  ```bash
  cd webapp
  source venv/bin/activate
  python manage.py migrate
  python manage.py runserver
  ```
- Open your browser and navigate to `http://127.0.0.1:8000/`.  
- Upload images via the web interface and view defect detection results in real-time.

## Results
The trained CNN models achieved high accuracy on aerospace surface defect detection tasks, with validation accuracy exceeding 95%. The deployed web application successfully performs inference on uploaded images, demonstrating robust defect classification and localization capabilities. Detailed evaluation metrics and test results can be found in the `ml/notebooks/` directory.

## Future Enhancements
- Add support for multiple model architectures and defect detection tasks  
- Improve the UI/UX of the web interface  
- Develop REST API endpoints for programmatic access  
- Integrate continuous training and deployment pipelines  
- Provide Docker support for easier deployment and scalability
