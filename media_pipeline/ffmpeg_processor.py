import subprocess

class MediaPipeline:
    """High-performance wrapper for FFmpeg audio normalization and batching."""
    LOUDNORM_TEMPLATE = "loudnorm=I={i}:TP={tp}:LRA={lra}"

    def normalize_batch(self, files, target_i=-16.0, batch_size=10):
        filter_str = self.LOUDNORM_TEMPLATE.format(i=target_i, tp=-1.5, lra=11)
        for i in range(0, len(files), batch_size):
            batch = files[i : i + batch_size]
            for file_path in batch:
                cmd = ["ffmpeg", "-hide_banner", "-i", file_path, "-af", filter_str, f"out_{file_path}"]
                subprocess.run(cmd, check=True, capture_output=True)

if __name__ == "__main__":
    pipeline = MediaPipeline()
    pipeline.normalize_batch(["audio1.wav", "audio2.wav"], batch_size=2)
