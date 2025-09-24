"""
数据处理模块
用于处理和预处理大模型应用中的数据
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import json
import os

class DataProcessor:
    """数据处理器"""
    
    def __init__(self, data_dir=None):
        self.data_dir = data_dir or "data"
        os.makedirs(self.data_dir, exist_ok=True)
    
    def load_csv_data(self, file_path):
        """加载CSV数据"""
        try:
            data = pd.read_csv(file_path)
            return data
        except Exception as e:
            print(f"加载CSV数据时出错: {e}")
            return None
    
    def load_json_data(self, file_path):
        """加载JSON数据"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data
        except Exception as e:
            print(f"加载JSON数据时出错: {e}")
            return None
    
    def save_json_data(self, data, file_path):
        """保存数据为JSON格式"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存JSON数据时出错: {e}")
            return False
    
    def preprocess_text(self, texts):
        """文本预处理"""
        # 简单的文本预处理示例
        processed_texts = []
        for text in texts:
            # 转换为小写
            text = text.lower()
            # 移除多余空格
            text = ' '.join(text.split())
            processed_texts.append(text)
        return processed_texts
    
    def split_data(self, data, test_size=0.2, random_state=42):
        """分割数据集为训练集和测试集"""
        if isinstance(data, pd.DataFrame):
            train_data, test_data = train_test_split(
                data, test_size=test_size, random_state=random_state
            )
            return train_data, test_data
        else:
            # 对于列表或其他数据类型
            split_idx = int(len(data) * (1 - test_size))
            train_data = data[:split_idx]
            test_data = data[split_idx:]
            return train_data, test_data