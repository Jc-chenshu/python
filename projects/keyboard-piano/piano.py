import pygame
import sys
import math
import struct
from pynput import keyboard

# 初始化 pygame 混音器
pygame.mixer.init(frequency=44100, size=-16, channels=1)

# 音符频率表（C 大调）
note_freq = {
    'a': 261.63,   # do
    's': 293.66,   # re
    'd': 329.63,   # mi
    'f': 349.23,   # fa
    'g': 392.00,   # sol
    'h': 440.00,   # la
    'j': 493.88,   # si
}

def generate_sine_wave(freq, duration=0.3, sample_rate=44100, amplitude=0.3):
    """生成正弦波的 Sound 对象"""
    num_samples = int(sample_rate * duration)
    max_amp = 32767 * amplitude
    samples = []
    for i in range(num_samples):
        t = i / sample_rate
        value = int(max_amp * math.sin(2.0 * math.pi * freq * t))
        samples.append(value)
    # 转为 16 位有符号小端字节序
    sound_bytes = struct.pack('<' + 'h' * num_samples, *samples)
    return pygame.mixer.Sound(buffer=sound_bytes)

# 预先生成每个音符对应的 Sound 对象（避免每次按键重新生成）
sounds = {key: generate_sine_wave(freq) for key, freq in note_freq.items()}

def on_press(key):
    try:
        # 获取按下的字符键（小写）
        char = key.char.lower() if hasattr(key, 'char') and key.char else None
        if char in sounds:
            sounds[char].play()
        # ESC 键退出
        if key == keyboard.Key.esc:
            return False
    except AttributeError:
        pass

def on_release(key):
    pass

print("按下 a s d f g h j 七个键演奏音符，按 ESC 退出。")

# 启动键盘监听
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()