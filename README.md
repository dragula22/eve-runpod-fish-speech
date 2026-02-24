# Eve's Fish Speech V1.5 RunPod Endpoint

Fish Speech V1.5 is an incredibly heavy but ultra-realistic TTS model that supports cloning emotion directly from a reference file. Rather than running this on your local machine and starving your GPU, this folder contains everything needed to spin it up as a **Serverless Endpoint** on RunPod.

> **Serverless Benefit**: You only pay per *second* of generated audio, rather than keeping a GPU running 24/7.

## How to Deploy

1. Ensure you have Docker installed (or use a GitHub Actions script).
2. Build the Docker Container:
   `docker build -t your-docker-username/eve-fish-speech:latest .`
3. Push it to your Docker Hub:
   `docker push your-docker-username/eve-fish-speech:latest`
4. Go to **RunPod -> Serverless -> New Endpoint**.
5. Select **Custom Worker**.
6. Enter `your-docker-username/eve-fish-speech:latest` as the image name.
7. Set the GPU to something fast like an RTX 4090 or A40.
8. Click **Deploy**.

## Grabbing your API Key
Once deployed, RunPod gives you an API link (e.g., `https://api.runpod.ai/v2/YOUR_ENDPOINT_ID/runsync`). 
Take your `YOUR_ENDPOINT_ID` and save it to your `eve_core/.env` file as `RUNPOD_VOICE_ENDPOINT=YOUR_ENDPOINT_ID`.

Eve will use this endpoint ID with your `RUNPOD_API_KEY` to talk to you in real-time.
