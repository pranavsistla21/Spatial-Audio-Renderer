import soundfile as sf
import sounddevice as sd
import matplotlib.pyplot as plt
import numpy as np

#load 
filename = "../audio/speech.wav"

audio, sample_rate = sf.read(filename)

print("Successfully loaded audio!")
print("---------------------------")
print(f"Sample Rate : {sample_rate} Hz")
print(f"Channels    : {audio.shape[1] if audio.ndim > 1 else 1}")
print(f"Samples     : {len(audio)}")

duration = len(audio) / sample_rate

print(f"Duration    : {duration:.2f} seconds")


#Plot Waveform


time = np.linspace(
    0,
    duration,
    len(audio)
)

plt.figure(figsize=(12,4))

if audio.ndim == 1:
    plt.plot(time, audio)

else:
    plt.plot(time, audio[:,0], label="Left")
    plt.plot(time, audio[:,1], label="Right")
    plt.legend()

plt.title("Waveform")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()

# Playback

print("Playing audio...")

sd.play(audio, sample_rate)

sd.wait()

print("Finished.")
