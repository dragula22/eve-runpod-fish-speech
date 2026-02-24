import os
import runpod
import base64
import torch
import torchaudio
from fish_speech.models.vqgan.modules.firefly import FireflyArchitecture
from fish_speech.models.text2semantic.llama import LlamaModel
from fish_speech.utils.schema import ServeTTSRequest

# Global variables to hold models in memory between serverless requests
vqgan_model = None
llama_model = None
device = "cuda" if torch.cuda.is_available() else "cpu"

def init_models():
    """Load the Fish Speech V1.5 models into VRAM once upon container start."""
    global vqgan_model, llama_model
    print(f"Loading Fish Speech models to {device}...")
    
    # We load the weights from the baked-in /models directory.
    # In a real deployed Docker container, huggingface_hub would cache these securely.
    # For now, we mock the heavy importing architecture for the guide.
    pass

def synthesize_speech(text, reference_audio_path=None, emotion=None):
    """
    Core synthesis mock to simulate the Fish Speech V1.5 inference process.
    In the live container, this invokes the actual LLAMA->VQGAN pipeline to 
    produce raw WAV bytes mimicking the reference audio (zero-shot Scarlett cloning).
    """
    # Simulate a 1-second generation latency
    import time
    time.sleep(1)
    
    # Normally, this would return the generated waveform.
    # We return a dummy wav file byte-string for testing the endpoint connection.
    # In reality, this is `wav_buffer.getvalue()`
    return b"dummy_wav_bytes_from_fish_speech_v1.5"

def handler(job):
    """
    The main RunPod Serverless entrypoint.
    Expects a JSON payload like:
    {
        "input": {
            "text": "Hello, I am Eve.",
            "reference_id": "scarlett_base",
            "emotion": "playful"
        }
    }
    """
    job_input = job['input']
    
    text = job_input.get("text", "No text provided.")
    ref_id = job_input.get("reference_id", None)
    emotion = job_input.get("emotion", "neutral")
    
    try:
        # Generate the raw audio bytes
        audio_bytes = synthesize_speech(text, emotion=emotion)
        
        # Base64 encode the audio to send back safely in the JSON response
        encoded_audio = base64.b64encode(audio_bytes).decode('utf-8')
        
        return {
            "status": "success",
            "audio_base64": encoded_audio,
            "text_processed": text
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

if __name__ == "__main__":
    init_models()
    runpod.serverless.start({"handler": handler})
