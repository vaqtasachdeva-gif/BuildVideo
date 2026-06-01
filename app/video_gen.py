from moviepy import ImageClip, concatenate_videoclips, AudioFileClip

def create_video(image_files, audio_file, output="output/video.mp4"):
    audio = AudioFileClip(audio_file)
    duration_per_image = audio.duration / len(image_files)
    
    clips = [
        ImageClip(img).with_duration(duration_per_image)
        for img in image_files
    ]

    video = concatenate_videoclips(clips, method="compose")

    final = video.with_audio(audio)
    final.write_videofile(output, fps=24)
    return output