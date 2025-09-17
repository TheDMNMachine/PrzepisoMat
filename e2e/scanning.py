from typing import List

from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import tempfile

from pydantic import BaseModel
from pydantic_ai import Agent, BinaryContent



router = APIRouter()

class NutritionInfo(BaseModel):
    kcal: float
    protein_g: float
    fat_g: float
    carbs_g: float

class Ingredient(BaseModel):
    name: str
    amount: float
    unit: str
    nutrition_per_100g: NutritionInfo

class RecipeResult(BaseModel):
    ingredients: List[Ingredient]
    servings: int | None = None

agent = Agent(
    model="openai:gpt-4o",
    name="RecipeExtractor",
    output_type=RecipeResult,
    system_prompt=(
        "You are an assistant that extracts structured recipe data from images or text. "
        "Return a list of ingredients with name, amount, unit, and nutrition per 100g, "
        "and optionally the number of servings. Respond ONLY in JSON following the given schema."
    )
)


@router.post("/screen", response_model=RecipeResult)
async def get_recipe_from_screenshot(image: UploadFile = File(...)):
    contents = await image.read()
    file_path = os.path.join('.', image.filename)

    with open(file_path, "wb") as f:
        f.write(contents)

    result = await agent.run(
        [
            "Read data as recipe, ingredients, steps of cooking and so on ?",
            BinaryContent(data=contents, media_type="image/jpeg"),
        ]
    )

    return result.output