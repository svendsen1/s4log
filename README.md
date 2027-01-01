# s4log

Logs a WaterRower S4 session over USB and converts it to a `.tcx` file for Strava.

## Requirements

- Linux, Python 3
- `pyserial`: `sudo apt install python3-serial`
- User in the `dialout` group: `sudo usermod -aG dialout $USER` (log out and in again)

## Run

Connect the S4, wake the monitor, then:

```
cd app
./runs4log.sh
```

Press Ctrl+C to stop logging. The converter runs automatically afterwards.