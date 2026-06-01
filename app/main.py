import argparse
import os
from .llm import generate_scripts
from .text_to_speech import text_to_speech
from .image_gen import generate_image
from .video_gen import create_video

def generate_script(topic, style):
    return generate_scripts(topic, style)

def process_scenes(script):
    if isinstance(script, str):
        scenes = [s.strip() for s in script.split('.') if s.strip()]
    else:
        scenes = [s.strip() for s in script if s.strip()]
    if not scenes:
        raise ValueError("No valid scenes to process.")
    full_text = ' '.join(scenes)
    return scenes, full_text

def convert_to_speech(full_text):
    return text_to_speech(full_text)

def generate_images(scenes):
    image_files = []
    for i, scene in enumerate(scenes):
        img_file = f"output/img_{i}.png"
        generate_image(scene, img_file)
        image_files.append(img_file)
    return image_files

def create_final_video(image_files, audio_file):
    return create_video(image_files, audio_file, output="output/final_video.mp4")

# Create output folder
os.makedirs("output", exist_ok=True)

parser = argparse.ArgumentParser()
parser.add_argument("--topic", type=str, required=True, help="Video topic")
parser.add_argument("--style", type=str, default="kids story video", help="Video style")
args = parser.parse_args()

#1 Generate script
script = generate_script(args.topic, args.style)
print(f"Generated script: {script}")

#2 Process scenes
scenes, full_text = process_scenes(script)
print(f"Full text: {full_text}")

#3 Convert script to speech
audio_file = convert_to_speech(full_text)
print(f"Audio file created at: {audio_file}")

#4 Generate images for each scene
image_files = generate_images(scenes)

#5 Create the final video
video_file = create_final_video(image_files, audio_file)
print(f"Video created successfully at {video_file}")