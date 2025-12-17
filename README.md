# AI-Driven Product Availability Detection

This project is an AI-powered system for detecting product availability on retail shelves using images and videos.

## Features
- Image upload → detects products and annotates them
- Video upload → frame-by-frame object detection + annotated video
- Generates product counts and alerts for low/out-of-stock products
- Built with YOLOv8, FastAPI, OpenCV, and Python

## Installation

```bash
git clone <https://github.com/RaoHamayun/AI-Driven-Product-Availability-Detection.git>
cd ai-visual-analysis/backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8001
