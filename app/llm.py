import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_scripts(topic, video_description):
    prompt = f"""
    Create a kids story about {topic}.

    Make it around 5 minutes long (~300 words).

    Break it into 30 scenes.
    Each scene should be 1 simple sentence.

    Use very simple English.
    No symbols like **.

    Format:
    Scene 1: ...
    Scene 2: ...
    Scene 3: ...
    ...
    Scene 20: ...
    Only plain text.
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False   # ✅ THIS FIXES YOUR ERROR
        }
    )

    data = response.json()  # now safe
    text = data["response"]

    # Extract scenes
    scenes = [
        line.split(":", 1)[-1].strip()
        for line in text.split("\n")
        if "Scene" in line and len(line.strip()) > 10
    ]
    return scenes
   
