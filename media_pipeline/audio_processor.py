import subprocess
import logging

def normalize_audio_batch(media_files: list[str], target_i: float = -16.0):
    """Executes FFmpeg loudnorm filter across a batch of video files."""
    for path in media_files:
        try:
            cmd = [
                "ffmpeg", "-y", "-i", path, "-af", 
                f"loudnorm=I={target_i}:TP=-2.0:LRA=11",
                "-c:v", "copy", f"out_{path}"
            ]
            subprocess.run(cmd, check=True, capture_output=True)
        except subprocess.CalledProcessError as e:
            logging.error(f"FFmpeg error on {path}: {e.stderr.decode()}")

if __name__ == "__main__":
    normalize_audio_batch(["video1.mp4", "video2.mp4"])
