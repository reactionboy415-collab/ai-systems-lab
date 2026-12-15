import subprocess

def normalize_audio(input_file: str, output_file: str):
    """Executes FFmpeg loudnorm filter for R128 compliance."""
    command = [
        "ffmpeg", "-i", input_file, "-af", "loudnorm=I=-23:LRA=7:tp=-2",
        "-c:a", "pcm_s16le", "-ar", "48000", "-y", output_file
    ]
    return subprocess.run(command, check=True, capture_output=True)

def frame_batcher(stream, size: int = 30):
    """Batches raw frame sequences to optimize processing throughput."""
    batch = []
    for frame in stream:
        batch.append(frame)
        if len(batch) >= size:
            yield batch
            batch = []
