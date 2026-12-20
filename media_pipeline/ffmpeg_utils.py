import subprocess
from typing import List, Generator

class FFmpegWrapper:
    def __init__(self, binary: str = "ffmpeg"):
        self.binary = binary

    def normalize_audio(self, src: str, dst: str) -> None:
        """Run EBU R128 normalization filter via FFmpeg subprocess."""
        args = [self.binary, "-i", src, "-af", "loudnorm", "-y", dst]
        subprocess.run(args, check=True, capture_output=True)

    def chunk_frames(self, frames: List[bytes], size: int) -> Generator:
        """Yield fixed-size batches from raw frame sequence for ingestion."""
        for i in range(0, len(frames), size):
            yield frames[i : i + size]
