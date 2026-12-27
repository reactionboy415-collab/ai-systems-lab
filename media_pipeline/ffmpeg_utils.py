import subprocess

def run_media_pipeline(input_file, output_img, target_db=-16):
    """Executes FFmpeg with integrated loudnorm and frame sampling."""
    audio_filter = f"loudnorm=I={target_db}:TP=-1.5:LRA=11"
    video_filter = "fps=1/5,scale=1280:-1"
    
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-i", input_file, "-af", audio_filter,
        "-vf", video_filter, "-f", "image2", "-vframes", "10", output_img
    ]
    
    process = subprocess.run(cmd, capture_output=True, text=True)
    if process.returncode != 0:
        raise RuntimeError(f"FFmpeg pipeline error: {process.stderr}")
    return process.stdout
