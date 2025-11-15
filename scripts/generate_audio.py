from gtts import gTTS
from pydub import AudioSegment
import os

"""
音频生成脚本

功能：将 resources/questions 目录下的 txt 文件转换为音频文件，保存到 resources/audio 目录
支持子目录结构，保持原有的目录层次

目录结构：
- resources/questions/  - 存放问题文本文件（.txt格式），支持子目录
- resources/audio/      - 存放生成的音频文件（.mp3格式），保持相同的目录结构

使用方法：
1. 在 resources/questions/ 目录下放置 .txt 文件（支持子目录）
2. 运行 python scripts/generate_audio.py
3. 生成的音频文件将保存在 resources/audio/ 目录下，保持相同的目录结构

示例：
resources/questions/en/frontend_developer.txt -> resources/audio/en/frontend_developer.mp3
resources/questions/vi/software_developer.txt -> resources/audio/vi/software_developer.mp3
"""


def process_txt_to_audio(txt_file_path, output_dir, relative_path="", silence_duration=10000):
    """
    将单个txt文件转换为音频，每行前添加静音

    Args:
        txt_file_path: txt文件路径
        output_dir: 输出目录
        relative_path: 相对于questions目录的路径，用于创建子目录
        silence_duration: 静音时长（毫秒），默认10秒
    """
    # 创建静音
    silence = AudioSegment.silent(duration=silence_duration)

    # 存储所有音频片段
    audio_segments = []

    # 获取文件名（不含扩展名）作为输出文件名
    base_name = os.path.splitext(os.path.basename(txt_file_path))[0]

    print(f"正在处理文件: {base_name}")

    try:
        with open(txt_file_path, "r", encoding="utf-8") as file:
            for i, question in enumerate(file.readlines()):
                question = question.strip()  # 移除换行符和空格

                if question:  # 跳过空行
                    print(f"  正在处理第 {i+1} 行: {question[:50]}...")

                    # 生成语音
                    tts = gTTS(text=question, lang="en")
                    temp_filename = f"temp_audio_{i}.mp3"
                    tts.save(temp_filename)

                    # 加载音频文件
                    audio = AudioSegment.from_mp3(temp_filename)

                    # 在语音前添加静音
                    audio_with_silence = silence + audio

                    # 添加到音频片段列表
                    audio_segments.append(audio_with_silence)

                    # 删除临时文件
                    os.remove(temp_filename)

        # 合并所有音频片段
        if audio_segments:
            print(f"  正在合并音频...")
            final_audio = sum(audio_segments)

            # 创建输出子目录（如果存在相对路径）
            if relative_path:
                output_subdir = os.path.join(output_dir, relative_path)
                os.makedirs(output_subdir, exist_ok=True)
                output_filename = os.path.join(output_subdir, f"{base_name}.mp3")
            else:
                output_filename = os.path.join(output_dir, f"{base_name}.mp3")
            
            final_audio.export(output_filename, format="mp3")
            print(f"  完成！输出文件: {output_filename}")
            print(f"  总时长: {len(final_audio) / 1000:.2f} 秒")
            return True
        else:
            print(f"  警告：文件 {base_name} 中没有找到任何文本内容")
            return False

    except Exception as e:
        print(f"  错误：处理文件 {base_name} 时出错: {str(e)}")
        return False


def process_all_txt_files():
    """
    递归遍历resources/questions目录下的所有txt文件，生成对应的mp3文件到resources/audio目录
    保持原有的目录结构
    """
    # 获取脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # 获取项目根目录（scripts的父目录）
    project_root = os.path.dirname(script_dir)

    # 定义目录路径
    questions_dir = os.path.join(project_root, "resources", "questions")
    audio_dir = os.path.join(project_root, "resources", "audio")

    # 创建目录（如果不存在）
    os.makedirs(questions_dir, exist_ok=True)
    os.makedirs(audio_dir, exist_ok=True)

    # 检查questions目录是否存在
    if not os.path.exists(questions_dir):
        print(f"错误：找不到questions目录 {questions_dir}")
        return

    # 递归查找所有txt文件
    txt_files = []
    for root, dirs, files in os.walk(questions_dir):
        for file in files:
            if file.endswith(".txt"):
                txt_file_path = os.path.join(root, file)
                # 计算相对于questions目录的路径
                relative_path = os.path.relpath(root, questions_dir)
                # 如果文件在根目录，relative_path会是'.'，我们将其设为空字符串
                if relative_path == ".":
                    relative_path = ""
                txt_files.append((txt_file_path, relative_path))

    if not txt_files:
        print(f"在 {questions_dir} 目录及其子目录中没有找到任何txt文件")
        return

    print(f"找到 {len(txt_files)} 个txt文件，开始处理...")
    print("=" * 50)

    # 处理每个txt文件
    success_count = 0
    for txt_file_path, relative_path in txt_files:
        if process_txt_to_audio(txt_file_path, audio_dir, relative_path):
            success_count += 1
        print("-" * 30)

    print("=" * 50)
    print(f"处理完成！成功处理 {success_count}/{len(txt_files)} 个文件")
    print(f"生成的mp3文件保存在: {audio_dir}")
    print("目录结构已保持与questions目录一致")


if __name__ == "__main__":
    process_all_txt_files()
