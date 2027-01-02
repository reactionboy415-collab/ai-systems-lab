import subprocess

def process_media(input_path: str, output_path: str, batch_size: int = 60):
    # loudnorm parameters: Integrated=-16, True Peak=-1.5, LRA=11
    audio_filter = "loudnorm=I=-16:TP=-1.5:LRA=11"
    video_filter = f"select='not(mod(n,{batch_size}))'"
    
    cmd = [
        "ffmpeg", "-y", "-i", input_path,
        "-af", audio_filter,
        "-vf", f"{video_filter},setpts=N/FRAME_RATE/TB",
        "-c:v", "libx264", "-crf", "23", output_path
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg failed: {result.stderr}")

if __name__ == "__main__":
    process_media("input.mp4", "output_processed.mp4")
