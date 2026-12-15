import subprocess

def process_media_pipeline(input_file: str, frames: list, batch_size: int = 16):
    """Wrapper for audio normalization and frame batching logic."""
    # 1. Normalize audio using EBU R128 loudnorm filter
    norm_cmd = ["ffmpeg", "-i", input_file, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "out.wav", "-y"]
    subprocess.run(norm_cmd, capture_output=True, check=True)

    # 2. Batch process frames for downstream ingestion
    batched_frames = [frames[i : i + batch_size] for i in range(0, len(frames), batch_size)]

    return f"Processed {len(batched_frames)} batches and normalized audio."

if __name__ == "__main__":
    # Example usage with dummy frame data
    print(process_media_pipeline("test.mp4", list(range(100))))
