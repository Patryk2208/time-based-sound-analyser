# from matplotlib import pyplot as plt
# import scipy.io.wavfile as wavfile
# import numpy as np
#
# from soundviewer.time_frame_processing import ste, volume
#
#
# def main():
#     # Read WAV file
#     sample_rate, data = wavfile.read("../assets/test_f32.wav")
#     frame_length = 1024
#
#     # Create time axis
#     raw_time = range(len(data))
#     time = np.array(raw_time) / sample_rate
#     frame_time = np.arange(len(data) // frame_length) * frame_length / sample_rate
#
#     # Plot waveform
#     plt.plot(time, data, label="Waveform")
#     plt.xlabel("Time")
#
#     ste_data_channel1 = ste(frame_length, data[:, 0])
#     ste_data_channel2 = ste(frame_length, data[:, 1])
#     plt.plot(frame_time, ste_data_channel1, label="Channel 1 STE")
#     plt.plot(frame_time, ste_data_channel2, label="Channel 2 STE")
#
#     volume1 = volume(frame_length, data[:, 0])
#     volume2 = volume(frame_length, data[:, 1])
#     plt.plot(frame_time, volume1, label="Channel 1 Vol")
#     plt.plot(frame_time, volume2, label="Channel 2 Vol")
#
#
#     plt.show()
#
# if __name__ == "__main__":
#     main()
import numpy as np

from soundviewer.frame_analysis import compute_autocorrelation, compute_amdf
from window import AudioAnalyzerApp
import tkinter as tk


def main():
    root = tk.Tk()
    app = AudioAnalyzerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()