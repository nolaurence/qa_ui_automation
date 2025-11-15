#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文本相似度计算脚本
计算 resources/questions/ 目录下的原始文本与 resources/asr/ 目录下ASR识别文本的相似度
"""

import os
import difflib
from pathlib import Path
from typing import Dict, Tuple, List
import re
from collections import Counter
import math


class TextSimilarityCalculator:
    """文本相似度计算器"""

    def __init__(self):
        self.questions_dir = Path("resources/questions")
        self.asr_dir = Path("resources/asr")

    def load_text_file(self, file_path: Path) -> str:
        """加载文本文件内容"""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read().strip()
        except Exception as e:
            print(f"❌ 读取文件 {file_path} 失败: {e}")
            return ""

    def preprocess_text(self, text: str) -> str:
        """预处理文本：去除多余空格、标点符号等"""
        # 去除多余空格
        text = re.sub(r"\s+", " ", text)
        # 去除标点符号（保留字母、数字、空格）
        text = re.sub(r"[^\w\s]", "", text)
        # 转换为小写
        text = text.lower().strip()
        return text

    def calculate_levenshtein_similarity(self, text1: str, text2: str) -> float:
        """计算Levenshtein距离相似度"""
        if not text1 and not text2:
            return 1.0
        if not text1 or not text2:
            return 0.0

        # 使用difflib计算相似度
        similarity = difflib.SequenceMatcher(None, text1, text2).ratio()
        return similarity

    def calculate_cosine_similarity(self, text1: str, text2: str) -> float:
        """计算余弦相似度"""
        if not text1 and not text2:
            return 1.0
        if not text1 or not text2:
            return 0.0

        # 分词
        words1 = text1.split()
        words2 = text2.split()

        # 创建词汇表
        vocab = set(words1 + words2)

        # 计算词频向量
        vector1 = Counter(words1)
        vector2 = Counter(words2)

        # 计算点积
        dot_product = sum(vector1[word] * vector2[word] for word in vocab)

        # 计算向量模长
        norm1 = math.sqrt(sum(vector1[word] ** 2 for word in vocab))
        norm2 = math.sqrt(sum(vector2[word] ** 2 for word in vocab))

        # 避免除零
        if norm1 == 0 or norm2 == 0:
            return 0.0

        # 计算余弦相似度
        similarity = dot_product / (norm1 * norm2)
        return similarity

    def calculate_jaccard_similarity(self, text1: str, text2: str) -> float:
        """计算Jaccard相似度"""
        if not text1 and not text2:
            return 1.0
        if not text1 or not text2:
            return 0.0

        # 分词并转换为集合
        words1 = set(text1.split())
        words2 = set(text2.split())

        # 计算交集和并集
        intersection = words1.intersection(words2)
        union = words1.union(words2)

        # 避免除零
        if len(union) == 0:
            return 0.0

        # 计算Jaccard相似度
        similarity = len(intersection) / len(union)
        return similarity

    def calculate_word_overlap_similarity(self, text1: str, text2: str) -> float:
        """计算词汇重叠相似度"""
        if not text1 and not text2:
            return 1.0
        if not text1 or not text2:
            return 0.0

        # 分词并转换为集合
        words1 = set(text1.split())
        words2 = set(text2.split())

        # 计算重叠词汇数
        overlap = len(words1.intersection(words2))
        total = len(words1.union(words2))

        # 避免除零
        if total == 0:
            return 0.0

        # 计算重叠相似度
        similarity = overlap / total
        return similarity

    def calculate_similarity_scores(self, text1: str, text2: str) -> Dict[str, float]:
        """计算多种相似度指标"""
        # 预处理文本
        processed_text1 = self.preprocess_text(text1)
        processed_text2 = self.preprocess_text(text2)

        # 计算各种相似度
        scores = {
            "Levenshtein相似度": self.calculate_levenshtein_similarity(
                processed_text1, processed_text2
            ),
            "余弦相似度": self.calculate_cosine_similarity(
                processed_text1, processed_text2
            ),
            "Jaccard相似度": self.calculate_jaccard_similarity(
                processed_text1, processed_text2
            ),
            "词汇重叠相似度": self.calculate_word_overlap_similarity(
                processed_text1, processed_text2
            ),
        }

        return scores

    def find_matching_files(self) -> List[Tuple[Path, Path]]:
        """查找匹配的文件对"""
        matching_files = []

        # 获取questions目录下的所有txt文件
        question_files = list(self.questions_dir.glob("*.txt"))

        for question_file in question_files:
            # 查找对应的ASR文件
            asr_file = self.asr_dir / question_file.name

            if asr_file.exists():
                matching_files.append((question_file, asr_file))
            else:
                print(f"⚠️  未找到对应的ASR文件: {asr_file}")

        return matching_files

    def analyze_similarity(self) -> Dict[str, Dict[str, float]]:
        """分析所有文件对的相似度"""
        results = {}
        matching_files = self.find_matching_files()

        if not matching_files:
            print("❌ 未找到任何匹配的文件对")
            return results

        print(f"🔍 找到 {len(matching_files)} 对文件需要比较")
        print("=" * 60)

        for question_file, asr_file in matching_files:
            print(f"\n📁 比较文件对:")
            print(f"   原始文本: {question_file}")
            print(f"   ASR文本: {asr_file}")

            # 加载文本内容
            original_text = self.load_text_file(question_file)
            asr_text = self.load_text_file(asr_file)

            if not original_text or not asr_text:
                print("   ❌ 文件内容为空，跳过")
                continue

            # 计算相似度
            similarity_scores = self.calculate_similarity_scores(
                original_text, asr_text
            )

            # 存储结果
            file_key = question_file.stem
            results[file_key] = similarity_scores

            # 显示结果
            print(f"   📊 相似度分析结果:")
            for metric, score in similarity_scores.items():
                percentage = score * 100
                print(f"      {metric}: {percentage:.2f}%")

            # 显示文本长度对比
            print(f"   📏 文本长度对比:")
            print(f"      原始文本: {len(original_text)} 字符")
            print(f"      ASR文本: {len(asr_text)} 字符")

            # 显示差异摘要
            self.show_differences(original_text, asr_text)

        return results

    def show_differences(self, text1: str, text2: str) -> None:
        """显示文本差异摘要"""
        print(f"   🔍 差异分析:")

        # 使用difflib生成差异
        diff = difflib.unified_diff(
            text1.splitlines(keepends=True),
            text2.splitlines(keepends=True),
            fromfile="原始文本",
            tofile="ASR文本",
            lineterm="",
        )

        diff_lines = list(diff)

        if len(diff_lines) <= 3:  # 只有头部信息，没有实际差异
            print("      ✅ 文本内容完全一致")
        else:
            # 统计差异行数
            added_lines = sum(
                1
                for line in diff_lines
                if line.startswith("+") and not line.startswith("+++")
            )
            removed_lines = sum(
                1
                for line in diff_lines
                if line.startswith("-") and not line.startswith("---")
            )

            print(f"      ➕ 新增行数: {added_lines}")
            print(f"      ➖ 删除行数: {removed_lines}")

            # 显示前几个差异示例
            diff_examples = [
                line for line in diff_lines[3:] if line.startswith(("+", "-", " "))
            ][:5]
            if diff_examples:
                print(f"      📝 差异示例:")
                for line in diff_examples:
                    if line.startswith("+"):
                        print(f"        + {line[1:].strip()}")
                    elif line.startswith("-"):
                        print(f"        - {line[1:].strip()}")

    def generate_summary_report(self, results: Dict[str, Dict[str, float]]) -> None:
        """生成汇总报告"""
        if not results:
            return

        print("\n" + "=" * 60)
        print("📊 相似度分析汇总报告")
        print("=" * 60)

        # 计算平均相似度
        metrics = list(next(iter(results.values())).keys())
        avg_scores = {metric: 0.0 for metric in metrics}

        for file_scores in results.values():
            for metric, score in file_scores.items():
                avg_scores[metric] += score

        for metric in metrics:
            avg_scores[metric] /= len(results)

        print(f"\n📈 平均相似度:")
        for metric, avg_score in avg_scores.items():
            percentage = avg_score * 100
            print(f"   {metric}: {percentage:.2f}%")

        # 按相似度排序
        print(f"\n🏆 文件相似度排名:")
        file_rankings = []
        for file_name, scores in results.items():
            # 使用Levenshtein相似度作为主要排名依据
            main_score = scores["Levenshtein相似度"]
            file_rankings.append((file_name, main_score))

        file_rankings.sort(key=lambda x: x[1], reverse=True)

        for i, (file_name, score) in enumerate(file_rankings, 1):
            percentage = score * 100
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            print(f"   {medal} {file_name}: {percentage:.2f}%")

        # 质量评估
        print(f"\n📋 质量评估:")
        overall_avg = sum(avg_scores.values()) / len(avg_scores)
        overall_percentage = overall_avg * 100

        if overall_percentage >= 90:
            quality = "🟢 优秀"
        elif overall_percentage >= 80:
            quality = "🟡 良好"
        elif overall_percentage >= 70:
            quality = "🟠 一般"
        else:
            quality = "🔴 需要改进"

        print(f"   整体质量: {quality} ({overall_percentage:.2f}%)")

        if overall_percentage < 80:
            print(f"   💡 建议: 考虑优化ASR识别算法或音频质量")


def main():
    """主函数"""
    print("🎯 文本相似度分析工具")
    print("=" * 60)

    calculator = TextSimilarityCalculator()

    # 分析相似度
    results = calculator.analyze_similarity()

    # 生成汇总报告
    calculator.generate_summary_report(results)

    print(f"\n✅ 分析完成！")
    print(f"📁 结果已保存到内存中，可以进一步处理")


if __name__ == "__main__":
    main()
