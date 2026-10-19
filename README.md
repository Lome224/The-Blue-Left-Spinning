# The Blue Left Spinning

Single-board motor controller running on an Arduino Nano plus supporting
Python / Max MSP tooling on the host.

## Repo layout

The two studies (table and gate ablation, pause variants) are in
[experiments/](experiments/README.md): variant patches, synthetic session CSVs, replay and
analysis scripts, and results. Audio recordings are kept outside git (`recordings/`, Drive).

```text
.
├── firmware/
│   └── nano/                  Arduino Nano firmware
├── host/                      Python application package
│   ├── __init__.py
│   ├── main.py                Serial sensor → OSC application
│   ├── modbus.py              Modbus packet helpers
│   ├── osc.py                 OSC client
│   ├── utils.py               Environment and dependency checks
│   └── diagnostics/           Manual troubleshooting tools
│       ├── __init__.py
│       ├── check_sensor.py
│       └── check_osc.py
├── max/
│   ├── SynthOG.maxpat         Max MSP patch (exhibited)
│   └── tables/moreObvious.txt Final two-band coll table
├── experiments/               Ablation and pause-variant studies
├── scripts/                   Helper scripts
├── docs/
│   └── HARDWARE.md            Pinout, wiring, and control-flow diagrams
├── platformio.ini             PlatformIO project
├── justfile                   All common commands
├── environment.yml           Conda / mamba environment
├── requirements.txt          Python pip dependencies
└── .env.example               Local configuration template
```

## Firmware quick start

```bash
just ports             # list USB serial devices, mark the best-guess Nano
just build             # compile
just upload            # compile + flash (reads BOARD_PORT from .env)
just monitor           # open a serial monitor at 115200 baud
just upload_monitor    # upload, wait for reset, then monitor
```

The port lives in `.env` as `BOARD_PORT=/dev/cu.usbserial-210`. If the device
ever moves, run `just ports` and update that one line. Any recipe also accepts
a one-off override: `just upload port=/dev/cu.usbserial-123`.

Firmware tuning (pins, ramp times, ToF thresholds, telemetry) lives in
[firmware/nano/Config.h](firmware/nano/Config.h). Edit, `just upload`, done. See
[docs/HARDWARE.md](docs/HARDWARE.md) for the wiring diagram and how the
control logic fits together.

## Python side

Run once after cloning or when `environment.yml` changes:

```bash
just py_setup
```

`just py_setup` prefers `mamba` when available and falls back to `conda`, so
the repo works on machines that only have one of them installed. The Python
recipes use the same tool automatically via `... run -n lorem-ipsum ...`, so
you do not have to activate the env for repo commands. For an interactive
shell, use whichever tool is installed:

```bash
conda activate lorem-ipsum
# or
mamba activate lorem-ipsum
```

Run these commands from the repository root:

```bash
just py_check       # verify the env imports cleanly
just py_master      # run python -m host.main
just -- py_master --help  # show application options without opening serial ports
```

The Max patch lives at [max/SynthOG.maxpat](max/SynthOG.maxpat).

With the `lorem-ipsum` environment activated, run the manual diagnostics
from the repository root:

```bash
python -m host.diagnostics.check_osc     # send sample OSC data to Max on port 8000
python -m host.diagnostics.check_sensor  # read the connected Modbus sensor
```

The sensor diagnostic uses `SENSOR_PORT` and `SENSOR_BAUD` from `.env` and
requires the optional `pymodbus` package, which is not included in the current
dependency manifests. These diagnostics run until interrupted with Ctrl+C;
they are manual tools. Future automated tests belong in a separate `tests/`
directory.

`python-osc` is installed by pip through `environment.yml`, because it is not
available as a conda-forge package. If OSC imports are missing, run
`just py_setup` first, or `just pip_install` to refresh only the pip packages
inside the `lorem-ipsum` env.

## Notes

- `.env` is local-only and ignored by git. Use `.env.example` as its shape.
- On macOS, prefer `/dev/cu.*` over `/dev/tty.*` for uploads and monitors.
- `just monitor` uses `scripts/serial_monitor.py` (a small termios-based
  monitor) instead of PlatformIO's built-in one, because PlatformIO's
  monitor is flaky on this macOS setup.
- `environment.yml` and `requirements.txt` keep the Python side reproducible.
