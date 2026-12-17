import subprocess

def batch_process_audio(input_paths: list[str], output: str):
    """Wraps FFmpeg to apply loudnorm filters over multiple audio frames."""
    inputs = [arg for path in input_paths for arg in ("-i", path)]
    filter_cfg = f"concat=n={len(input_paths)}:v=0:a=1,loudnorm=I=-16"
    cmd = ["ffmpeg", "-y", "-hide_banner"] + inputs + ["-filter_complex", filter_cfg, output]
    try:
        proc = subprocess.run(cmd, capture_output=True, check=True, text=True)
        return proc.returncode == 0
    except subprocess.CalledProcessError as err:
        print(f"Pipeline Error: {err.stderr}")
        return False

if __name__ == "__main__":
    # Batching two audio segments into a normalized output
    batch_process_audio(["segment_1.wav", "segment_2.wav"], "final.mp3")
