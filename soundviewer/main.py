from matplotlib import pyplot as plt
import scipy.io.wavfile as wavfile
import numpy as np

def main():
    # Read WAV file
    sample_rate, data = wavfile.read("../assets/test.wav")

    # Create time axis
    time = range(len(data))
    time = np.array(time) / sample_rate

    # Plot waveform
    plt.plot(time, data)
    plt.xlabel("Time")
    plt.ylabel("Amplitude")
    plt.title("Waveform")
    plt.show()

if __name__ == "__main__":
    main()