import subprocess, itertools

def run_pipeline(input_file: str, batch_size: int = 30):
    # FFmpeg command for integrated loudnorm pass
    cmd = [
        "ffmpeg", "-i", input_file, 
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", 
        "-f", "f32le", "pipe:1"
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)

    def get_batches(stream):
        while True:
            chunk = list(itertools.islice(stream, batch_size))
            if not chunk: break
            yield chunk

    return proc, get_batches(proc.stdout)
