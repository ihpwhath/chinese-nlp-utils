#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中文文本分析工具
功能：统计字符数、词数、句子数
"""

import re

def analyze_text(text):
    """
    分析中文文本
    """
    # 统计字符数（不含空格）
    char_count = len(re.sub(r'\s', '', text))
    
    # 统计词数（简单按空格和标点分割）
    words = re.findall(r'[\w]+', text)
    word_count = len(words)
    
    # 统计句子数（按句号、问号、感叹号分割）
    sentences = re.split(r'[。！？]+', text)
    sentence_count = len([s for s in sentences if s.strip()])
    
    return {
        '字符数': char_count,
        '词数': word_count,
        '句子数': sentence_count
    }

def main():
    # 示例文本
    sample_text = "自然语言处理是人工智能的一个重要方向。它研究如何让计算机理解、生成和处理人类语言！你觉得这个工具怎么样？"
    
    print("=== 中文文本分析工具 ===")
    print(f"\n待分析文本：\n{sample_text}\n")
    
    result = analyze_text(sample_text)
    
    print("分析结果：")
    for key, value in result.items():
        print(f"  {key}: {value}")

if __name__ == '__main__':
    main()
