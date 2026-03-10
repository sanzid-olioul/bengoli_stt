import io
from celery import shared_task
from pydub import AudioSegment
from banglaspeech2text import Speech2Text

# Initialize STT model once
stt_model = Speech2Text("large", compute_type="float16")

def convert_audio_to_wav(input_bytes: bytes, target_sample_rate: int = 16000) -> io.BytesIO:
    """
    Convert any input audio (mp3, webm, ogg, wav, etc.) to mono WAV in-memory.
    Returns a BytesIO containing WAV data.
    """
    audio = AudioSegment.from_file(io.BytesIO(input_bytes))
    audio = audio.set_channels(1).set_frame_rate(target_sample_rate)
    wav_io = io.BytesIO()
    audio.export(wav_io, format="wav")
    wav_io.seek(0)
    return wav_io

@shared_task
def process_audio_task(audio_bytes: bytes) -> str:
    """
    Celery task to process audio bytes:
    1. Convert to mono WAV
    2. Run STT model
    3. Return recognized text
    """
    try:
        wav_io = convert_audio_to_wav(audio_bytes)
        segments = stt_model.recognize(wav_io, return_segments=True)
        text = " ".join(seg.text for seg in segments)
        return text
    except Exception as e:
        return f"Error: {str(e)}"