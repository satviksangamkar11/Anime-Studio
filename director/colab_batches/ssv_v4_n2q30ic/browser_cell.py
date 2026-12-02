from google.colab import drive, auth; drive.mount('/content/drive'); auth.authenticate_user()
import io, zipfile, subprocess, threading, time, shutil, os, glob, hashlib
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
assert os.path.exists('/content/drive/MyDrive/wan2gp_cache/CACHE_OK.json'), 'no CACHE_OK on Drive'
buf = io.BytesIO(); dl = MediaIoBaseDownload(buf, build('drive', 'v3').files().get_media(fileId='1ithYIBtfbKkEFj8M_ZgH_2H8MtCBwzjv')); done = False
while not done: _, done = dl.next_chunk()
assert hashlib.sha256(buf.getvalue()).hexdigest() == '0665e99d08da5798068879fc688905018696aaa5386fe4ff7e2e053f71355ca9', 'zip sha mismatch'
B = '/content/batch'; zipfile.ZipFile(buf).extractall(B)
for line in open(f'{B}/SHA256SUMS'):
    h, n = line.split(); n = n.lstrip('*')
    if os.path.exists(f'{B}/{n}'): assert hashlib.sha256(open(f'{B}/{n}', 'rb').read()).hexdigest() == h, n
for f in ['upload_00.py', 'upload_01.py', 'upload_02.py', 'upload_wheel.py']: exec(open(f'{B}/{f}').read())
print(subprocess.run('nvidia-smi --query-gpu=name,memory.total --format=csv,noheader; df -h /content | tail -1; ls -la /content/_blob0.txt /content/wheels', shell=True, capture_output=True, text=True).stdout)
os.makedirs('/content/out', exist_ok=True)
RD = '/content/drive/MyDrive/renders/ssv_v4_n2q30ic/logs'; os.makedirs(RD, exist_ok=True)
p = subprocess.Popen('cd /content && python /content/batch/run.py > /content/out/run_stdout.log 2>&1', shell=True)
def save_logs():
    for f in glob.glob('/content/out/*.txt') + glob.glob('/content/out/*.log') + glob.glob('/content/out/*.json') + glob.glob('/content/out/*.csv'):
        try: shutil.copy2(f, RD)
        except Exception as e: print('log copy', f, e)
def watch():
    t0 = time.time()
    while p.poll() is None and time.time() - t0 < 9000:   # 2.5 h hard stop for the whole run
        save_logs(); time.sleep(120)
    if p.poll() is None: p.kill()
    save_logs(); time.sleep(60)   # run.py already copied the mp4 to Drive renders/ssv_v4_n2q30ic
    from google.colab import runtime; runtime.unassign()
threading.Thread(target=watch, daemon=True).start()
print('RENDER STARTED pid', p.pid)
