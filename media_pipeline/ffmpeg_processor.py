import subprocess

def stream_batch(frames: list, audio_path: str, batch_size: int = 10):
    """Processes video frames in batches with EBU R128 audio normalization."""
    norm_cmd = ["ffmpeg", "-i", audio_path, "-af", "loudnorm=I=-16:TP=-1.5", "-f", "wav", "-"]
    
    for i in range(0, len(frames), batch_size):
        batch = frames[i : i + batch_size]
        # Execute batch encoding via stdin pipe
        subprocess.run(["ffmpeg", "-f", "rawvideo", "-i", "pipe:0", "out.mp4"],
                     input=b"".join(batch), capture_output=True)
    
    return subprocess.run(norm_cmd, capture_output=True)
