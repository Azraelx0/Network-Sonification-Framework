"""Receives timeline events over UDP and drives the FMOD score.

    python listener.py           listen on UDP 9500 for timeline.py --play
    python listener.py --demo    play a short example of every sound without the laptop

Press q (or Ctrl+C) to stop.
"""
import argparse
import ctypes
import json
import math
import msvcrt
import os
import socket
import time
from pathlib import Path

PORT = 9500
FMOD_VERSION = 0x00020315  # must match the installed FMOD Engine (2.03.15)
HERE = Path(__file__).resolve().parent
BANKS = HERE / "fmod" / "Build" / "Desktop"
API = Path(r"C:\Program Files (x86)\FMOD SoundSystem\FMOD Studio API Windows\api")
LEVELS = {"baseline": 0.0, "infection": 1.0, "c2": 2.0}
SIXTEENTH = 60 / 86 / 4  # check-ins snap to this grid (86 BPM)
NOTES = [0, 3, 5, 7, 10, -2, -5, -7, -9, 12, -12]  # D minor pentatonic around the pizzicato's D, one per server
PANS = [0.0, -0.5, 0.5, -0.8, 0.8, -0.25, 0.25, -0.65, 0.65, -1.0, 1.0]
ACCENT_VOLUME = {"info": 0.2, "malware": 1.0}  # evidence strength
MAX_RATE = 1_000_000  # bytes/s that counts as full level for the session drone
START = None  # time the first message arrived


def load_fmod():
    for d in (HERE / "lib", API / "core" / "lib" / "x64", API / "studio" / "lib" / "x64"):
        if d.is_dir():
            os.add_dll_directory(str(d))
    core = ctypes.CDLL("fmod.dll")
    studio = ctypes.CDLL("fmodstudio.dll")
    return core, studio


def rate_level(bytes_per_second):
    return min(1.0, math.log10(bytes_per_second + 1) / math.log10(MAX_RATE + 1))


class Score:
    def __init__(self):
        self.core, self.fmod = load_fmod()
        self.system = ctypes.c_void_p()
        self.music = ctypes.c_void_p()
        self.state = None
        self.servers = {}
        self.pending = []
        self.last_slot = -1
        self.sessions = {}

        self.check(self.fmod.FMOD_Studio_System_Create(ctypes.byref(self.system), FMOD_VERSION),
                   "create system", "FMOD Engine version must match FMOD_VERSION")
        self.check(self.fmod.FMOD_Studio_System_Initialize(self.system, 64, 0, 0, None),
                   "initialize")

        for name in ("Master.bank", "Master.strings.bank"):
            bank = ctypes.c_void_p()
            self.check(self.fmod.FMOD_Studio_System_LoadBankFile(
                self.system, str(BANKS / name).encode(), 0, ctypes.byref(bank)),
                f"load {name}", f"build the project in FMOD Studio (F7), expected it in {BANKS}")

        music_desc = self.get_event("event:/Network")
        self.check(self.fmod.FMOD_Studio_EventDescription_CreateInstance(
            music_desc, ctypes.byref(self.music)), "create Network instance")
        self.check(self.fmod.FMOD_Studio_EventInstance_Start(self.music), "start Network")
        self.music_start = time.time()
        self.checkin_desc = self.get_event("event:/Checkin")

        # added one at a time in FMOD; each sound works once its event exists
        self.accent_desc = self.get_event("event:/Accent", optional=True)
        self.download_desc = self.get_event("event:/Download", optional=True)
        self.session_desc = self.get_event("event:/Session", optional=True)
        self.set_state("baseline")

    def check(self, result, what, hint=""):
        if result != 0:
            raise RuntimeError(f"FMOD error {result} on {what}" + (f" ({hint})" if hint else ""))

    def get_event(self, path, optional=False):
        desc = ctypes.c_void_p()
        result = self.fmod.FMOD_Studio_System_GetEvent(self.system, path.encode(), ctypes.byref(desc))
        if result != 0 and optional:
            print(f"  ({path} not in the banks yet, skipping that sound)")
            return None
        self.check(result, f"find {path}", "check the event name and that it's assigned to Master, then rebuild")
        return desc

    def one_shot(self, desc, volume=1.0, pitch=1.0, params=()):
        if desc is None:
            return
        inst = ctypes.c_void_p()
        self.check(self.fmod.FMOD_Studio_EventDescription_CreateInstance(desc, ctypes.byref(inst)), "create one-shot")
        self.fmod.FMOD_Studio_EventInstance_SetVolume(inst, ctypes.c_float(volume))
        self.fmod.FMOD_Studio_EventInstance_SetPitch(inst, ctypes.c_float(pitch))
        for name, value in params:
            self.fmod.FMOD_Studio_EventInstance_SetParameterByName(inst, name, ctypes.c_float(value), 1)
        self.fmod.FMOD_Studio_EventInstance_Start(inst)
        self.fmod.FMOD_Studio_EventInstance_Release(inst)

    def set_state(self, label):
        if label == self.state or label not in LEVELS:
            return
        self.check(self.fmod.FMOD_Studio_EventInstance_SetParameterByName(
            self.music, b"Level", ctypes.c_float(LEVELS[label]), 0), f"set Level for {label}")
        self.state = label
        print(f"  >> State = {label}")

    def checkin(self, server):
        # each new server gets the next note and stereo position
        if server not in self.servers:
            self.servers[server] = len(self.servers)
            if len(self.servers) > 1:
                print(f"  >> new server #{len(self.servers)}: {server}")
        i = self.servers[server]
        pitch = 2 ** (NOTES[i % len(NOTES)] / 12)
        pan = PANS[i % len(PANS)]

        # hold the pluck until the next free sixteenth note so it lands on the beat
        slot = math.ceil((time.time() - self.music_start) / SIXTEENTH)
        slot = max(slot, self.last_slot + 1)
        self.last_slot = slot
        self.pending.append((self.music_start + slot * SIXTEENTH, pitch, pan))

    def accent(self, evidence):
        self.one_shot(self.accent_desc, volume=ACCENT_VOLUME[evidence])

    def download(self):
        self.one_shot(self.download_desc)

    def session(self, msg):
        if self.session_desc is None:
            return
        key = msg.get("session") or msg.get("dest")
        if msg["phase"] == "start" and key not in self.sessions:
            inst = ctypes.c_void_p()
            self.check(self.fmod.FMOD_Studio_EventDescription_CreateInstance(
                self.session_desc, ctypes.byref(inst)), "create Session")
            self.fmod.FMOD_Studio_EventInstance_Start(inst)
            self.sessions[key] = inst
        inst = self.sessions.get(key)
        if inst is None:
            return
        if msg["phase"] == "end":
            self.fmod.FMOD_Studio_EventInstance_Stop(inst, 0)
            self.fmod.FMOD_Studio_EventInstance_Release(inst)
            del self.sessions[key]
            return
        self.fmod.FMOD_Studio_EventInstance_SetParameterByName(inst, b"Down", ctypes.c_float(rate_level(msg.get("down", 0))), 0)
        self.fmod.FMOD_Studio_EventInstance_SetParameterByName(inst, b"Up", ctypes.c_float(rate_level(msg.get("up", 0))), 0)

    def update(self):
        now = time.time()
        due = [p for p in self.pending if p[0] <= now]
        self.pending = [p for p in self.pending if p[0] > now]
        for _, pitch, pan in due:
            self.one_shot(self.checkin_desc, pitch=pitch, params=[(b"Pan", pan)])
        self.fmod.FMOD_Studio_System_Update(self.system)

    def close(self):
        if self.music:
            self.fmod.FMOD_Studio_EventInstance_Stop(self.music, 0)
            for inst in self.sessions.values():
                self.fmod.FMOD_Studio_EventInstance_Stop(inst, 0)
            for _ in range(25):
                self.update()
                time.sleep(0.02)
        self.fmod.FMOD_Studio_System_Release(self.system)


def handle(score, msg):
    global START
    if START is None:
        START = time.time()
    kind = msg.get("type")
    if kind != "activity" and msg.get("phase") != "update":
        print(f"{time.time() - START:7.1f}s  {msg.get('time', ''):<10} {kind:<9} "
              f"{msg.get('state', ''):<10} {msg.get('detail', '')}")
    if msg.get("state"):
        score.set_state(msg["state"])
    if kind == "c2":
        score.checkin(msg.get("host") or msg.get("dest"))
    elif kind == "download":
        score.download()
    elif kind in ACCENT_VOLUME:
        score.accent(kind)
    elif kind == "session":
        score.session(msg)


def check_quit():
    # press q to exit
    if msvcrt.kbhit() and msvcrt.getwch().lower() == "q":
        raise KeyboardInterrupt


def wait(score, seconds):
    end = time.time() + seconds
    while time.time() < end:
        check_quit()
        score.update()
        time.sleep(0.01)


def demo(score):
    steps = [
        (0, {"type": "info", "state": "baseline", "detail": "soft accent (INFO alert)"}),
        (4, {"type": "malware", "state": "infection", "detail": "strong accent (MALWARE alert)"}),
        (8, {"type": "download", "state": "infection", "detail": "download motif"}),
        (12, {"type": "session", "phase": "start", "session": 1, "up": 200, "down": 6300, "state": "infection", "detail": "session drone starts"}),
    ]
    steps += [(16 + i * 0.7, {"type": "c2", "state": "c2", "host": "server-a", "detail": "check-in, server A"}) for i in range(4)]
    steps += [(20 + i * 1.3, {"type": "c2", "state": "c2", "host": f"server-{i}", "detail": f"check-in, server {i + 1}"}) for i in range(6)]
    steps += [(30, {"type": "session", "phase": "end", "session": 1, "state": "c2", "detail": "session drone ends"})]
    start = time.time()
    for at, msg in steps:
        wait(score, start + at - time.time())
        handle(score, msg)
    wait(score, 4)


def listen(score):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("0.0.0.0", PORT))
    sock.settimeout(0.01)  # short timeout keeps FMOD updating, plucks on time, and lets q through
    print(f"Listening on UDP {PORT}, press q to stop")
    try:
        while True:
            try:
                data, _ = sock.recvfrom(65535)
                handle(score, json.loads(data))
            except socket.timeout:
                pass
            except ValueError:
                print("  (skipped bad message)")
            check_quit()
            score.update()
    finally:
        sock.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    score = Score()
    try:
        demo(score) if args.demo else listen(score)
    except KeyboardInterrupt:
        pass
    finally:
        score.close()
        print("Stopped")