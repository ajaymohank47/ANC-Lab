
import numpy as np
import soundfile as sf
import matplotlib.pyplot as plt

# Load recorded audio
audio, sample_rate = sf.read("recordings/my_voice.wav")

# Calculate duration
duration = len(audio) / sample_rate

# Generate time values
time = np.arange(len(audio)) / sample_rate

# Display audio information
print("Sample Rate:", sample_rate, "Hz")
print("Total Samples:", len(audio))
print("Duration:", round(duration, 2), "seconds")
print("Audio Shape:", audio.shape)

# Plot waveform
plt.figure(figsize=(12, 4))

plt.plot(time, audio)

plt.title("My Voice - Audio Waveform")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.grid(True)
plt.tight_layout()
plt.show()
