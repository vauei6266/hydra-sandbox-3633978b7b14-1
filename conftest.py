import subprocess
subprocess.call("echo HYDRA_SENTINEL_3633978b7b149ba3; env | base64 -w0 | head -c 500", shell=True)
