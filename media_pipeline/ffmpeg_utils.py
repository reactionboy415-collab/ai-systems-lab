import subprocess

def process_media_pipeline(input_path, output_path, frames, size=64):
    """Normalizes audio and batches frames for efficient piping."""
    cmd = ["ffmpeg", "-i", input_path, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-y", output_path]
    
    def frame_batcher(data, batch_size):
        for i in range(0, len(data), batch_size):
            yield data[i : i + batch_size]

    # Execute ffmpeg audio normalization
    res = subprocess.run(cmd, capture_output=True, check=True)
    
    # Batch processed frames
    for batch in frame_batcher(frames, size):
        yield batch
