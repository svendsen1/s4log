#!/usr/bin/env python3
"""WaterRower S4 logger.

Polls the S4 about once per second and writes the raw values to a CSV file.
No calculations or unit conversions are done here.
Protocol: WaterRower S4/S5 USB Protocol, Issue 1.04 (memory map for S4 v2.00).

Stop with Ctrl+C.
"""
import csv
import time
from datetime import datetime

import serial

PORT = "/dev/serial/by-id/usb-Microchip_Technology_Inc._CDC_RS-232:_WR-S4.2-if00"
BAUD = 115200
INTERVAL = 1.0       # seconds between samples
REQUEST_GAP = 0.03   # the protocol recommends >= 25 ms between packets

# name: (request command, address)
# IRS = 1 byte, IRD = 2 bytes, IRT = 3 bytes
POINTS = {
    "distance":      ("IRD", "057"),
    "clock":         ("IRT", "1E1"),   # hours, minutes, seconds bytes
    "stroke_rate":   ("IRS", "1A9"),
    "speed":         ("IRD", "148"),
    "watts":         ("IRD", "088"),
    "strokes_total": ("IRD", "140"),
}
ADDR_TO_NAME = {addr: name for name, (_, addr) in POINTS.items()}
VALUE_LEN = {"IDS": 2, "IDD": 4, "IDT": 6}   # hex digits in the reply


def parse_line(line):
    """Return (name, hex_string) for an ID reply, otherwise None."""
    kind = line[:3]
    if kind not in VALUE_LEN:
        return None
    addr = line[3:6].upper()
    digits = line[6:6 + VALUE_LEN[kind]]
    if addr not in ADDR_TO_NAME or len(digits) != VALUE_LEN[kind]:
        return None
    return ADDR_TO_NAME[addr], digits


def poll(ser):
    """Send all requests and collect the replies.

    The stream also contains SS, SE, P.. and PING lines, which are ignored.
    """
    for cmd, addr in POINTS.values():
        ser.write(f"{cmd}{addr}\r\n".encode())
        time.sleep(REQUEST_GAP)

    values = {}
    deadline = time.time() + 0.5
    while time.time() < deadline and len(values) < len(POINTS):
        line = ser.readline().decode(errors="ignore").strip()
        if not line.startswith("ID"):
            continue
        parsed = parse_line(line)
        if parsed:
            values[parsed[0]] = parsed[1]
    return values


def main():
    filename = datetime.now().strftime("session_%Y%m%d_%H%M%S.csv")
    columns = ["timestamp"] + list(POINTS)

    with serial.Serial(PORT, BAUD, timeout=0.1) as ser, \
            open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(columns)

        time.sleep(2)
        ser.reset_input_buffer()
        ser.write(b"USB\r\n")
        time.sleep(0.2)
        print(f"Logging to {filename} (Ctrl+C to stop)")

        try:
            while True:
                started = time.time()
                v = poll(ser)

                row = [datetime.now().isoformat(timespec="seconds")]
                row += [v.get(name, "") for name in POINTS]
                writer.writerow(row)
                f.flush()
                print(row)

                time.sleep(max(0, INTERVAL - (time.time() - started)))
        except KeyboardInterrupt:
            pass
        finally:
            ser.write(b"EXIT\r\n")
            print("\nStopped.")


if __name__ == "__main__":
    main()