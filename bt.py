import hid

VID = 0x054c
PID = 0x09cc

device = hid.device()  # створюємо екземпляр device, з малої літери
device.open(VID, PID)

try:
    while True:
        data = device.read(64)
        if data:
            print(data)
except KeyboardInterrupt:
    device.close()
