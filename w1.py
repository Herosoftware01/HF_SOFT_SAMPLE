import serial
import time
import struct

COM_PORT = 'COM4' 
BAUD_RATE = 9600 

try:
    ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print(f"Connected to HC-05 on {COM_PORT}")
except Exception as e:
    print(f"Error opening serial port: {e}")
    exit(1)

try:
    while True:
        data_bytes = ser.readline()

        if not data_bytes:
            continue  

        try:
            weight = data_bytes.decode('utf-8', errors='ignore').strip()
            if weight:
                print(f"Weight: {weight} kg")
                continue
        except:
            pass

        if len(data_bytes) >= 4:
            try:
                weight = struct.unpack('<f', data_bytes[:4])[0]
                print(f"Weight: {weight} kg")
            except:
                pass

except KeyboardInterrupt:
    print("Exiting...")

finally:
    ser.close()
