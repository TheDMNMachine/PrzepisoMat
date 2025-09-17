# ADR 001: Current Solution Architecture

## Status
Accepted

## Context
PrzepisoMat is an application for food scanning and meal planning. The current architecture uses FastAPI as the web framework with an AI-powered recipe extraction feature that processes images to extract structured recipe data.

## Current Architecture
The application follows a simple architecture:

1. **FastAPI Web Application**
   - Main entry point through `main.py`
   - API endpoints organized in routers
   - Environment variables loaded from `.env` file

2. **Recipe Extraction Service**
   - Located in `e2e/scanning.py`
   - Uses `pydantic-ai` with GPT-4o model to extract recipe data from images
   - Provides a REST endpoint for uploading and processing images
   - Returns structured recipe data including ingredients and nutritional information

3. **Data Models**
   - Pydantic models for structured data validation and serialization
   - Models for nutritional information, ingredients, and recipe results

## Pros of Current Solution
1. **Simplicity**: The architecture is straightforward and easy to understand.
2. **Modern Stack**: Uses modern Python libraries (FastAPI, Pydantic) with type hints.
3. **AI Integration**: Leverages GPT-4o for intelligent recipe extraction from images.
4. **Structured Data**: Well-defined data models ensure consistent API responses.
5. **Scalability**: FastAPI provides high performance and can scale well.
6. **Developer Experience**: FastAPI's automatic documentation and validation improve developer experience.
7. **Flexibility**: The modular approach with routers allows for easy extension.

## Cons of Current Solution
1. **AI Dependency**: Heavy reliance on external AI services (OpenAI) creates a single point of failure.
2. **Cost Implications**: Using GPT-4o can become expensive with increased usage.
3. **Limited Error Handling**: The current implementation has minimal error handling for AI processing failures.
4. **File Management**: Temporary files are created but not properly cleaned up after processing.
5. **No Authentication**: The API endpoints lack authentication mechanisms.
6. **Limited Validation**: No validation of image formats or sizes before processing.
7. **No Caching**: Results are not cached, potentially leading to redundant AI processing.
8. **Testing**: No visible testing infrastructure for ensuring reliability.
9. **Deployment**: No clear deployment strategy or containerization.

## Decision
We will continue with the current architecture while addressing the identified cons in future iterations.

## Consequences
- The application provides a functional base for recipe extraction from images.
- Future work should focus on addressing the limitations, particularly around error handling, file management, and reducing AI dependency costs.
- As the application grows, we may need to consider more complex architectural patterns.