import subprocess
import re
import requests

CUDA_PAGE = "https://developer.nvidia.com/cuda-toolkit"

def get_local_cuda_version():
    try:
        result = subprocess.check_output(["nvidia-smi"], stderr=subprocess.STDOUT)
        text = result.decode("utf-8")
        match = re.search(r"CUDA Version:\s+(\d+\.\d+)", text)
        if match:
            return match.group(1)
    except Exception:
        pass
    return None

def get_latest_cuda_version():
    try:
        r = requests.get(CUDA_PAGE, timeout=5)
        match = re.search(r"CUDA Toolkit (\d+\.\d+)", r.text)
        if match:
            return match.group(1)
    except Exception:
        pass
    return None

def get_status():
    local = get_local_cuda_version()
    latest = get_latest_cuda_version()

    if not local or not latest:
        return "unknown"

    print(local, latest)

    return "uptodate" if local == latest else "outdated"

if __name__ == "__main__":
    print(get_status())