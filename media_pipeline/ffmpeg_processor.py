import subprocess

def stream_normalized_audio(input_uri: str, chunk_size: int = 8192):
    """Wraps FFmpeg loudnorm filter to stream batched audio frames."""
    cmd = [
        'ffmpeg', '-i', input_uri,
        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
        '-f', 's16le', '-ac', '1', '-ar', '16000', '-'
    ]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    try:
        while True:
            batch = process.stdout.read(chunk_size)
            if not batch:
                break
            yield batch
    finally:
        process.kill()
        process.wait()
