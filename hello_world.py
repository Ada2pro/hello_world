#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一个超级炫酷的 Hello World 程序
包含 ASCII 艺术、打字机效果、彩色输出、动画效果等
"""

import sys
import time
import random
import os
import math

# ANSI 颜色代码
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    # 背景色
    BG_RED = '\033[101m'
    BG_GREEN = '\033[102m'
    BG_YELLOW = '\033[103m'
    BG_BLUE = '\033[104m'
    BG_MAGENTA = '\033[105m'
    BG_CYAN = '\033[106m'
    # 移动光标
    UP = '\033[1A'
    DOWN = '\033[1B'
    RIGHT = '\033[1C'
    LEFT = '\033[1D'
    CLEAR_LINE = '\033[2K'
    SAVE_CURSOR = '\033[s'
    RESTORE_CURSOR = '\033[u'

def print_ascii_art():
    """打印 ASCII 艺术标题"""
    art = """
    ╔═══════════════════════════════════════╗
    ║                                       ║
    ║    ██╗  ██╗███████╗██╗     ██╗       ║
    ║    ██║  ██║██╔════╝██║     ██║       ║
    ║    ███████║█████╗  ██║     ██║       ║
    ║    ██╔══██║██╔══╝  ██║     ██║       ║
    ║    ██║  ██║███████╗███████╗███████╗  ║
    ║    ╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝  ║
    ║                                       ║
    ║    ██╗    ██╗ ██████╗ ██████╗ ██╗     ║
    ║    ██║    ██║██╔═══██╗██╔══██╗██║     ║
    ║    ██║ █╗ ██║██║   ██║██████╔╝██║     ║
    ║    ██║███╗██║██║   ██║██╔══██╗██║     ║
    ║    ╚███╔███╔╝╚██████╔╝██║  ██║███████╗║
    ║     ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚══════╝║
    ║                                       ║
    ╚═══════════════════════════════════════╝
    """
    colors = [Colors.RED, Colors.GREEN, Colors.YELLOW, Colors.BLUE, 
              Colors.MAGENTA, Colors.CYAN]
    print(random.choice(colors) + Colors.BOLD + art + Colors.RESET)

def typewriter_effect(text, delay=0.05, color=Colors.CYAN):
    """打字机效果打印文本"""
    print(color + Colors.BOLD, end='')
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print(Colors.RESET)

def rainbow_text(text):
    """彩虹文字效果"""
    colors = [Colors.RED, Colors.YELLOW, Colors.GREEN, Colors.CYAN, 
              Colors.BLUE, Colors.MAGENTA]
    result = ''
    for i, char in enumerate(text):
        if char == ' ':
            result += ' '
        else:
            result += colors[i % len(colors)] + char + Colors.RESET
    return result

def loading_spinner(duration=2, message="加载中"):
    """旋转加载动画"""
    spinner_chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    colors = [Colors.CYAN, Colors.GREEN, Colors.YELLOW, Colors.MAGENTA]
    start_time = time.time()
    i = 0
    
    while time.time() - start_time < duration:
        color = colors[i % len(colors)]
        char = spinner_chars[i % len(spinner_chars)]
        print(f'\r{color}{char} {message}...{Colors.RESET}', end='', flush=True)
        i += 1
        time.sleep(0.1)
    print(f'\r{Colors.GREEN}✓ {message}完成！{Colors.RESET}')

def progress_bar(duration=1.5, width=40):
    """进度条动画"""
    colors = [Colors.RED, Colors.YELLOW, Colors.GREEN, Colors.CYAN, Colors.BLUE]
    steps = 20
    
    for i in range(steps + 1):
        progress = i / steps
        filled = int(width * progress)
        bar = '█' * filled + '░' * (width - filled)
        color = colors[min(int(progress * len(colors)), len(colors) - 1)]
        percentage = int(progress * 100)
        print(f'\r{color}[{bar}] {percentage}%{Colors.RESET}', end='', flush=True)
        time.sleep(duration / steps)
    print()

def sparkle_effect(text, duration=2):
    """闪烁星星效果"""
    sparkles = ['✨', '⭐', '🌟', '💫', '⚡', '✨']
    colors = [Colors.YELLOW, Colors.CYAN, Colors.MAGENTA, Colors.GREEN]
    
    for _ in range(int(duration * 10)):
        sparkle = random.choice(sparkles)
        color = random.choice(colors)
        pos = random.randint(0, len(text) - 1)
        display_text = text[:pos] + color + sparkle + Colors.RESET + text[pos:]
        print(f'\r{display_text}', end='', flush=True)
        time.sleep(0.1)
    print(f'\r{text}')

def matrix_rain(duration=3, density=0.1):
    """矩阵雨效果（简化版）"""
    chars = '01'
    width = 50
    columns = [0] * width
    
    for _ in range(int(duration * 20)):
        line = ''
        for i in range(width):
            if random.random() < density:
                columns[i] = random.randint(5, 15)
            if columns[i] > 0:
                line += Colors.GREEN + random.choice(chars) + Colors.RESET
                columns[i] -= 1
            else:
                line += ' '
        print(f'\r{line}', end='', flush=True)
        time.sleep(0.05)
    print('\r' + ' ' * width)

def animated_ascii_art():
    """动态 ASCII 艺术（颜色变化）"""
    art = """
    ╔═══════════════════════════════════════╗
    ║                                       ║
    ║    ██╗  ██╗███████╗██╗     ██╗       ║
    ║    ██║  ██║██╔════╝██║     ██║       ║
    ║    ███████║█████╗  ██║     ██║       ║
    ║    ██╔══██║██╔══╝  ██║     ██║       ║
    ║    ██║  ██║███████╗███████╗███████╗  ║
    ║    ╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝  ║
    ║                                       ║
    ║    ██╗    ██╗ ██████╗ ██████╗ ██╗     ║
    ║    ██║    ██║██╔═══██╗██╔══██╗██║     ║
    ║    ██║ █╗ ██║██║   ██║██████╔╝██║     ║
    ║    ██║███╗██║██║   ██║██╔══██╗██║     ║
    ║    ╚███╔███╔╝╚██████╔╝██║  ██║███████╗║
    ║     ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚══════╝║
    ║                                       ║
    ╚═══════════════════════════════════════╝
    """
    colors = [Colors.RED, Colors.GREEN, Colors.YELLOW, Colors.BLUE, 
              Colors.MAGENTA, Colors.CYAN]
    
    for _ in range(3):
        color = random.choice(colors)
        print(color + Colors.BOLD + art + Colors.RESET)
        time.sleep(0.3)
        print('\033[15A')  # 向上移动15行

def explosion_effect():
    """爆炸效果"""
    frames = [
        "     💥     ",
        "    💥💥💥    ",
        "   💥💥💥💥💥   ",
        "  💥💥💥💥💥💥💥  ",
        " 💥💥💥💥💥💥💥💥💥 ",
        "💥💥💥💥💥💥💥💥💥💥💥",
    ]
    colors = [Colors.RED, Colors.YELLOW, Colors.MAGENTA]
    
    for frame in frames:
        color = random.choice(colors)
        print(f'\r{color}{Colors.BOLD}{frame}{Colors.RESET}', end='', flush=True)
        time.sleep(0.15)
    print()

def wave_text(text, cycles=2):
    """波浪文字效果"""
    colors = [Colors.CYAN, Colors.GREEN, Colors.YELLOW, Colors.MAGENTA]
    for cycle in range(cycles):
        for i in range(20):
            offset = int(3 * math.sin(i * 0.3))
            color = colors[cycle % len(colors)]
            spaces = ' ' * (10 + offset)
            print(f'\r{spaces}{color}{text}{Colors.RESET}', end='', flush=True)
            time.sleep(0.05)
    print(f'\r{" " * 20}{text}')

def glitch_text(text, iterations=5):
    """故障文字效果"""
    chars = '!@#$%^&*()_+-=[]{}|;:,.<>?'
    original = text
    
    for _ in range(iterations):
        glitched = ''
        for char in original:
            if random.random() < 0.3:
                glitched += random.choice(chars)
            else:
                glitched += char
        color = random.choice([Colors.RED, Colors.MAGENTA, Colors.CYAN])
        print(f'\r{color}{glitched}{Colors.RESET}', end='', flush=True)
        time.sleep(0.1)
    
    print(f'\r{Colors.GREEN}{original}{Colors.RESET}')

def countdown_animation():
    """倒计时动画"""
    for i in range(3, 0, -1):
        size = 3 - i + 1
        color = [Colors.RED, Colors.YELLOW, Colors.GREEN][i - 1]
        number = '█' * size * 2
        print(f'\r{color}{Colors.BOLD}{number} {i} {number}{Colors.RESET}', end='', flush=True)
        time.sleep(0.8)
    print(f'\r{Colors.GREEN}{Colors.BOLD}{"█" * 20} GO! {"█" * 20}{Colors.RESET}')
    time.sleep(0.5)
    print('\r' + ' ' * 50)

def main():
    """主函数"""
    # 清屏（Windows 和 Unix 兼容）
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # 倒计时动画
    print(Colors.CYAN + Colors.BOLD + "\n准备启动..." + Colors.RESET)
    time.sleep(0.5)
    countdown_animation()
    time.sleep(0.3)
    
    # 动态 ASCII 艺术
    print("\n")
    animated_ascii_art()
    time.sleep(0.5)
    
    # 加载动画
    print("\n")
    loading_spinner(1.5, "初始化系统")
    time.sleep(0.3)
    
    # 进度条
    print("\n" + Colors.BOLD + "加载程序模块..." + Colors.RESET)
    progress_bar(1.2)
    time.sleep(0.3)
    
    # 打字机效果
    print("\n")
    typewriter_effect(">>> 欢迎来到编程世界！", delay=0.03, color=Colors.GREEN)
    time.sleep(0.3)
    
    typewriter_effect(">>> 这是一个超级炫酷的 Hello World 程序", delay=0.02, color=Colors.YELLOW)
    time.sleep(0.3)
    
    # 故障文字效果
    print("\n")
    glitch_text("Hello, World!", iterations=8)
    time.sleep(0.5)
    
    # 爆炸效果
    print("\n")
    explosion_effect()
    time.sleep(0.3)
    
    # 彩虹文字（带闪烁）
    print("\n" + "=" * 50)
    sparkle_effect(rainbow_text("Hello, World! 🌍"), duration=1.5)
    print("=" * 50 + "\n")
    
    # 波浪文字效果
    print("\n")
    wave_text("欢迎来到未来！", cycles=2)
    time.sleep(0.5)
    
    # 矩阵雨效果
    print("\n" + Colors.DIM + "矩阵代码流..." + Colors.RESET)
    matrix_rain(duration=2, density=0.15)
    time.sleep(0.3)
    
    # 多语言问候（带动画）
    print("\n" + Colors.BOLD + "多语言问候：" + Colors.RESET + "\n")
    greetings = [
        ("English", "Hello, World!", Colors.CYAN),
        ("中文", "你好，世界！", Colors.GREEN),
        ("日本語", "こんにちは、世界！", Colors.YELLOW),
        ("Español", "¡Hola, Mundo!", Colors.RED),
        ("Français", "Bonjour, le Monde!", Colors.BLUE),
        ("Deutsch", "Hallo, Welt!", Colors.MAGENTA),
        ("Русский", "Привет, мир!", Colors.CYAN),
        ("한국어", "안녕하세요, 세계!", Colors.GREEN),
    ]
    
    for lang, greeting, color in greetings:
        # 每个问候语都有加载效果
        loading_spinner(0.3, f"加载 {lang}")
        print(f"  {color}{lang:12}{Colors.RESET}: {color}{Colors.BOLD}{greeting}{Colors.RESET}\n")
        time.sleep(0.15)
    
    # 最终效果
    print("\n" + "=" * 50)
    for _ in range(3):
        sparkle_effect(Colors.BOLD + Colors.GREEN + "✨ 编程让世界更美好！✨" + Colors.RESET, duration=0.5)
    print("=" * 50)
    
    # 结束动画
    print("\n")
    loading_spinner(1, "程序执行完成")
    print(f"\n{Colors.CYAN}{Colors.BOLD}感谢使用！祝您编程愉快！{Colors.RESET}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n" + Colors.RED + "程序已中断" + Colors.RESET)
        sys.exit(0)

