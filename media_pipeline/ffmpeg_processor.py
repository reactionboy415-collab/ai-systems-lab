import subprocess

def process_media_stream(input_file, batch_size=15):
    cmd = [
        'ffmpeg', '-i', input_file,
        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**8)
    f_size = 1920 * 1080 * 3
    while True:
        raw = proc.stdout.read(f_size * batch_size)
        if not raw: break
        yield [raw[i : i + f_size] for i in range(0, len(raw), f_size)]
    proc.wait()
