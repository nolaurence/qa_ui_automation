from gtts import gTTS
from pydub import AudioSegment
import os

text = [
    "How do you improve the performance of a web application?",
    "How does responsive design work, and what are common approaches?"
]
silence = AudioSegment.silent(duration=20000)
# 生成语音
audio_segments = []
for t in text:
    tts = gTTS(text=t, lang="en")
    temp_filename = f"temp.mp3"
    tts.save(temp_filename)

                    # 加载音频文件
    audio = AudioSegment.from_mp3(temp_filename)

                    # 在语音前添加静音
    audio_with_silence = silence + audio

                    # 添加到音频片段列表
    audio_segments.append(audio_with_silence)
final_audio = sum(audio_segments)
final_audio.export("test.mp3", format="mp3")