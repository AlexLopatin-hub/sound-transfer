import numpy as np
from numpy.fft import rfft, rfftfreq
from scipy.io.wavfile import read


ZERO_FREQ = 1000
ONE_FREQ = 2000
SYNC_FREQ = 1500
BIT_DURATION = 0.1

def main():
    raw_data = read("output.wav")

    sample_rate = raw_data[0]
    window_len = int(BIT_DURATION * sample_rate)
    data = raw_data[1]

    data = np.array_split(data, len(data) / sample_rate / BIT_DURATION)
    scale = rfftfreq(window_len, 1 / sample_rate)
    freqs = {0: ZERO_FREQ, 1: ONE_FREQ, 'sync': SYNC_FREQ}

    bits = []
    for sample in data:
        amplitudes = np.abs(rfft(sample))
        max_amp = np.argmax(amplitudes)
        freq = scale[max_amp]
        bit = next((k for k, v in freqs.items() if abs(v - freq) <= 200), None)
        if bit == 'sync':
            continue
        if bit is not None:
            bits.append(str(bit))
        else:
            raise Exception('Could not decode data')

    bytes = [''.join(bits[i:i+8]) for i in range(0, len(bits), 8)]
    bytes = [int(i, 2) for i in bytes]
    payload = "".join([chr(i) for i in bytes])
    print(f"{payload=}")

if __name__ == "__main__":
    main()
