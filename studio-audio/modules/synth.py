# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Nexus synth: spatial tone render, 5-lane (Audio Max x5) mixer, WAV out."""
import math, struct, wave
def render(path, freq=440, seconds=1, rate=44100, lanes=5):
    frames=[]
    for n in range(int(rate*seconds)):
        v=sum(math.sin(2*math.pi*freq*(1+i*0.5)*n/rate) for i in range(lanes))/lanes
        frames.append(struct.pack("<hh", int(v*12000), int(v*12000)))
    with wave.open(path,"wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(rate); w.writeframes(b"".join(frames))
    return path
