
import sounddevice as sd
import soundfile as sf

# Audio settings
DURATION = 10
SAMPLE_RATE = 16000
CHANNELS = 1

# Start recording
print("Recording will start in 2 seconds...")
sd.sleep(2000)

print("Recording started! Speak now.")

audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=CHANNELS,
    dtype="float32"
)

sd.wait()

print("Recording completed!")

# Save recording
sf.write("recordings/my_voice.wav", audio, SAMPLE_RATE)

print("Audio saved successfully!")
