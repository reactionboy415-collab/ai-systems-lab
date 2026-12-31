import subprocess

def process_audio_stream(input_file, batch_size=4096):
    """Applies loudnorm filter and yields batched audio frames."""
    args = [
        "ffmpeg", "-i", input_file, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "s16le", "-acodec", "pcm_s16le", "pipe:1"
    ]
    process = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        while True:
            batch = process.stdout.read(batch_size)
            if not batch:
                break
            yield batch
    finally:
        process.terminate()
