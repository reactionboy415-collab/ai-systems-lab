import subprocess

def stream_normalized_audio(input_file: str, batch_size: int = 4096):
    """FFmpeg wrapper for EBU R128 loudnorm filtering and frame batching."""
    command = [
        "ffmpeg", "-i", input_file, "-af", "loudnorm=I=-24:LRA=7:tp=-2.0",
        "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "pipe:1"
    ]
    process = subprocess.Popen(command, stdout=subprocess.PIPE, bufsize=10**6)
    try:
        while True:
            chunk = process.stdout.read(batch_size)
            if not chunk:
                break
            yield chunk
    finally:
        process.terminate()
        process.wait()
