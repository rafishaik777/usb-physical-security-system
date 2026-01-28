import time
import psutil

def detect_usb():
    print("Scanning for USB devices...")
    partitions = psutil.disk_partitions()

    for p in partitions:
        if 'removable' in p.opts.lower():
            print("⚠ Unauthorized USB Detected:", p.device)

while True:
    detect_usb()
    time.sleep(5)
