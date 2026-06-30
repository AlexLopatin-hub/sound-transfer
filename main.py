import numpy as np
from scipy.io.wavfile import write


SAMPLE_RATE = 44100
ZERO_FREQ = 1000
ONE_FREQ = 2000
SYNC_FREQ = 1500
BIT_DURATION = 0.1

def main():
    payload = "Hello, world!"
    # print(f"{payload=}")

    bytes = list(payload.encode(encoding="utf-8"))
    # print(f"{bytes=}")

    bits = [int(bit) for byte in bytes for bit in f"{byte:08b}"]
    # print(f"{bits=}")

    freqs = {0: ZERO_FREQ, 1: ONE_FREQ}
    t = np.linspace(0, BIT_DURATION, int(BIT_DURATION * SAMPLE_RATE))
    amplitude = np.iinfo(np.int16).max
    sync_signal = amplitude * np.sin(2. * np.pi * t * SYNC_FREQ)

    phase = 0.
    audio_chunks = []
    # creating sync signal that marks the start of transmission
    for bit in range(5):
        sync_signal = amplitude * np.sin(2. * np.pi * t * SYNC_FREQ + phase)
        phase += 2. * np.pi * SYNC_FREQ / SAMPLE_RATE
        audio_chunks.append(sync_signal)

    for bit in bits:
        note = amplitude * np.sin(2. * np.pi * t * freqs[bit] + phase)
        phase += 2. * np.pi * freqs[bit] / SAMPLE_RATE
        audio_chunks.append(note)
    data = np.concatenate(audio_chunks)

    write("output.wav", SAMPLE_RATE, data.astype(np.int16))


if __name__ == "__main__":
    main()
