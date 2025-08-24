
from dotenv import load_dotenv
load_dotenv()

#Step1a: Setup Text to Speech–TTS–model with gTTS
import os
from gtts import gTTS

def text_to_speech_with_gtts_old(input_text, output_filepath):
    language="en"

    audioobj= gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)


#input_text="Hi this is Ai with Aryan!"
#text_to_speech_with_gtts_old(input_text=input_text, output_filepath="gtts_testing.mp3")

#Step1b: Setup Text to Speech–TTS–model with ElevenLabs
import elevenlabs
from elevenlabs.client import ElevenLabs

ELEVENLABS_API_KEY=os.environ.get("sk_d1806f9a27b61b7cfc4d981abdeefbd1058f5e4a84cb5c72")

def text_to_speech_with_elevenlabs_old(input_text, output_filepath):
    client=ElevenLabs(api_key=ELEVENLABS_API_KEY)
    audio=client.generate(
        text= input_text,
        voice= "Jessica",
        output_format= "mp3_22050_32",
        model= "Eleven Flash v2.5"
    )
    elevenlabs.save(audio, output_filepath)

#text_to_speech_with_elevenlabs_old(input_text, output_filepath="elevenlabs_testing.mp3") 

#Step2: Use Model for Text output to Voice

import subprocess
import platform
import pydub

from pydub import AudioSegment

from gtts import gTTS
import subprocess
import platform
import os
from pydub import AudioSegment  # pip install pydub

# Convert MP3 to WAV
def convert_mp3_to_wav(mp3_file):
    wav_file = mp3_file.replace(".mp3", ".wav")
    sound = AudioSegment.from_mp3(mp3_file)
    sound.export(wav_file, format="wav")
    return wav_file

def text_to_speech_with_gtts(input_text, output_filepath):
    language = "en"

    # Generate TTS and save as MP3
    audioobj = gTTS(text=input_text, lang=language, slow=False)
    audioobj.save(output_filepath)

    os_name = platform.system()

    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            # Convert MP3 to WAV for Media.SoundPlayer
            wav_file = convert_mp3_to_wav(output_filepath)
            subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{wav_file}").PlaySync();'])
        elif os_name == "Linux":  # Linux
            subprocess.run(['aplay', output_filepath])  # Alternative: 'mpg123' or 'ffplay'
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")

# Example usage:
#text_to_speech_with_gtts("Hi, this is AI with Aryan, now with WAV conversion!", "gtts_test.mp3")





def text_to_speech_with_elevenlabs(input_text, output_filepath):
    client=ElevenLabs(api_key="sk_c28494610ef81d475bf6c43003ee4726de7bff4c1c3cce7a")
    audio=client.generate(
        text= input_text,
        voice= "Jessica",
        output_format= "mp3_22050_32",
        model= "Eleven Flash v2.5"
    )
    elevenlabs.save(audio, output_filepath)
    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        #elif os_name == "Windows":
            #subprocess.run(['powershell', '-c', f'$player = New-Object -ComObject WMPlayer.OCX; $player.URL = "{output_filepath}"; $player.controls.play(); while($player.playState -ne 1) {{ Start-Sleep -Milliseconds 100 }}'])
        elif os_name == "Windows":  # Windows
            #subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])
            wav_file = convert_mp3_to_wav(output_filepath)
            subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{wav_file}").PlaySync();'])
        elif os_name == "Linux":  # Linux
            subprocess.run(['aplay', output_filepath])  # Alternative: use 'mpg123' or 'ffplay'
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")

#text_to_speech_with_elevenlabs(input_text, output_filepath="elevenlabs_testing_autoplay.mp3")