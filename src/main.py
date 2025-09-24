"""
大模型应用学习环境主入口文件
"""

from .config import Config
from .models import ModelManager
from .data_processor import DataProcessor

def main():
    """主函数"""
    print("欢迎使用大模型应用学习环境!")
    
    # 初始化配置
    config = Config()
    print(f"数据目录: {config.DATA_DIR}")
    print(f"模型目录: {config.MODELS_DIR}")
    
    # 初始化模型管理器
    model_manager = ModelManager()
    
    # 初始化数据处理器
    data_processor = DataProcessor(config.DATA_DIR)
    
    # 示例: 显示可用的模型
    print("\n可用的模型:")
    print("- OpenAI GPT 系列")
    print("- Anthropic Claude 系列")
    print("- Hugging Face Transformers 模型")
    
    # 示例: 创建一个简单的数据处理流程
    sample_data = [
        "这是一个示例文本。",
        "这是另一个示例文本，用于演示数据处理。",
        "大模型应用需要大量的数据预处理。"
    ]
    
    processed_data = data_processor.preprocess_text(sample_data)
    print("\n预处理后的数据:")
    for i, text in enumerate(processed_data):
        print(f"{i+1}. {text}")
    
    print("\n环境搭建完成! 您可以开始学习和开发大模型应用了。")

if __name__ == "__main__":
    main()