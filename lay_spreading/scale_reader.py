import serial
import time
import threading

latest_weight = None
COM_PORTS = "COM4", 
BAUD_RATE = 9600

def read_scale():
    global latest_weight

    while True:
        for port in COM_PORTS:
            try:
                ser = serial.Serial(port, BAUD_RATE, timeout=1)
                time.sleep(1)
                print("Connected to", port)

                while True:
                    line = ser.readline().decode("utf-8", errors="ignore").strip()

                    if line:
                        print("Raw:", line)
                        try:
                            latest_weight = float(line)
                        except:
                            pass

            except Exception as e:
                pass

            finally:
                try:
                    ser.close()
                except:
                    pass
        
        time.sleep(1)

thread_started = False
