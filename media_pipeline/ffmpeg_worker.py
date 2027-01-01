import subprocess, os

def process_frames_to_audio(frame_batch, output_name):
    """Wraps FFmpeg to apply loudnorm filters on batched audio segments."""
    filter_chain = "loudnorm=I=-24:LRA=7:tp=-2.0"
    cmd = ["ffmpeg", "-f", "f32le", "-ar", "44100", "-i", "pipe:0",
           "-af", filter_chain, "-y", output_name]
    
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        for frame in frame_batch:
            proc.stdin.write(frame)
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("FFmpeg batch processing failed")

if __name__ == "__main__":
    print("Initialized audio pipeline with loudnorm normalization.")
