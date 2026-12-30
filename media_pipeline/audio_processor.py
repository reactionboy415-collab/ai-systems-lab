import subprocess

def process_audio_batch(files, target_lufs=-16.0):
    """Applies loudnorm filter to a batch of audio files."""
    for src, dst in files:
        cmd = [
            "ffmpeg", "-y", "-i", src,
            "-af", f"loudnorm=I={target_lufs}:TP=-1.5",
            "-c:a", "pcm_s16le", dst
        ]
        subprocess.run(cmd, check=True, capture_output=True)

if __name__ == "__main__":
    tasks = [("in1.wav", "out1.wav"), ("in2.wav", "out2.wav")]
    process_audio_batch(tasks)
