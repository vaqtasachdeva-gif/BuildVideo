from diffusers import StableDiffusionPipeline
import torch

pipe = None

def get_pipeline():
    global pipe
    if pipe is None:
        pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
        ).to("cpu")

        pipe.enable_attention_slicing()
    return pipe


def generate_image(prompt, filename):
    pipe = get_pipeline()
    
    character = "cute baby lion Leo, yellow fur, big eyes, smiling"

    final_prompt = f"""
    cartoon style, disney pixar style, kids animation,
    bright colors, soft lighting, 2D animation,
    {character},
    {prompt}
    """

    image = pipe(
        final_prompt,
        negative_prompt="realistic, photo, dark, horror"
    ).images[0]

    image.save(filename)
    return filename