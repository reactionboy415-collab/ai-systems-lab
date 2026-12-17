import subprocess

def process_media_batch(frames, audio_in, target_db=-16):
    """Applies loudnorm filter and batches frames for transmission."""
    cmd = [
        "ffmpeg", "-i", audio_in, "-af", f"loudnorm=I={target_db}", 
        "-f", "s16le", "-ac", "2", "-ar", "44100", "-"
    ]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as proc:
        batch_size = 16
        for i in range(0, len(frames), batch_size):
            batch = frames[i : i + batch_size]
            # Extract audio segment proportional to visual frame count
            audio_segment = proc.stdout.read(4096 * batch_size)
            yield {"video_batch": batch, "audio_segment": audio_segment}
            
    if proc.returncode and proc.returncode != 0:
        raise RuntimeError(f"FFmpeg process exited with code {proc.returncode}")
