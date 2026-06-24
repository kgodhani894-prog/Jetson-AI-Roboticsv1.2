import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write


SAMPLE_RATE = 16000


def record_audio(
    filename="input.wav",
    duration=5
):

    print("🎤 Recording...")


    audio = sd.rec(
        int(duration * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )


    sd.wait()


    write(
        filename,
        SAMPLE_RATE,
        audio
    )


    print("✅ Recording saved:", filename)



if __name__ == "__main__":

    record_audio()