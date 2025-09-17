# PrzepisoMat

[![Python 3.12+](https://img.shields.io/badge/Python-3.12+-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.116.1+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC%20BY--NC--ND%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/)
[![Status](https://img.shields.io/badge/Status-In%20Development-yellow.svg)]()
[![GitHub issues](https://img.shields.io/github/issues/TheDMNMachine/PrzepisoMat.svg)](https://github.com/TheDMNMachine/PrzepisoMat/issues)
[![GitHub stars](https://img.shields.io/github/stars/TheDMNMachine/PrzepisoMat.svg)](https://github.com/TheDMNMachine/PrzepisoMat/stargazers)

PrzepisoMat is an application for food scanning and meal planning. It uses AI-powered recipe extraction to process images and extract structured recipe data including ingredients and nutritional information.

## 📋 Table of Contents
- [Features](#features)
- [Built With](#built-with)
- [Installation](#installation)
- [Environment Setup](#environment-setup)
- [Running the Application](#running-the-application)
- [Future Development](#future-development)
- [License](#license)

## ✨ Features

- 📸 Upload food images to extract recipe information
- 📊 Get structured data about ingredients and nutritional values
- 🔌 API-based architecture for easy integration

## 🛠️ Built With

- [Python](https://www.python.org/) - Programming language
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [Pydantic-AI](https://github.com/pydantic/pydantic-ai) - AI-powered data extraction
- [OpenAI GPT-4o](https://openai.com/) - AI model for recipe extraction

## 📥 Installation

PrzepisoMat requires Python 3.12 or higher.

### 🚀 Using uv (recommended)

1. Install uv if you don't have it already:
   ```
   pip install uv
   ```

2. Clone the repository:
   ```
   git clone <repository-url>
   cd PrzepisoMat
   ```

3. Create a virtual environment and install dependencies:
   ```
   uv venv
   uv pip install -e .
   ```

## 🔧 Environment Setup

1. Create a `.env` file in the root directory based on the provided `.env.example`:
   ```
   OPENAI_API_KEY=your_openai_api_key
   ```

   You need to obtain an OpenAI API key from [OpenAI's platform](https://platform.openai.com/).

## 🚀 Running the Application

Start the application with:

```
python main.py
```

The API will be available at `http://localhost:8000`.

You can access the API documentation at `http://localhost:8000/docs`.

### 🔌 API Endpoints

- `POST /api/scan/screen` - Upload an image to extract recipe information

## 🔮 Future Development

The next steps in the application's evolution will include:

1. 🖥️ Adding a frontend interface for better user experience
2. 💾 Implementing database storage for recipes and user data
3. 🧠 Integrating RAG (Retrieval-Augmented Generation) solutions for improved recipe extraction
4. 📅 Adding functionality to generate meal plans for one week

## 📜 License

This project is licensed under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0).

This means you are free to:
- Share — copy and redistribute the material in any medium or format

Under the following terms:
- Attribution — You must give appropriate credit, provide a link to the license, and indicate if changes were made.
- NonCommercial — You may not use the material for commercial purposes.
- NoDerivatives — If you remix, transform, or build upon the material, you may not distribute the modified material.

For more information, see the [full license text](https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode).
