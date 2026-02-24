FROM runpod/pytorch:2.1.0-py3.10-cuda11.8.0-devel-ubuntu22.04

# Install basic system requirements
RUN apt-get update && apt-get install -y \
    git \
    ffmpeg \
    libsox-dev \
    portaudio19-dev \
    gcc \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Clone the official Fish Speech repository for the model architecture
WORKDIR /workspace
RUN git clone https://github.com/fishaudio/fish-speech.git .

# Install Python requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir runpod "huggingface_hub[cli]"

# Download the heavy Fish Speech 1.5 weights into the Docker container
# so RunPod doesn't have to download them every single API call (cold-start mitigation).
# RUN python -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='fishaudio/fish-speech-1.5', local_dir='checkpoints/fish-speech-1.5')"

# Copy our custom Serverless Event Handler
COPY handler.py .

# Run the handler
CMD ["python", "-u", "handler.py"]
