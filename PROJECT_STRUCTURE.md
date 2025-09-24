# 项目结构说明

## 目录结构

```
llms/
├── README.md                  # 项目说明文件
├── requirements.txt           # Python依赖包列表
├── .env.example              # 环境变量配置示例
├── PROJECT_STRUCTURE.md      # 项目结构说明文件
├── src/                      # 源代码目录
│   ├── __init__.py           # Python包初始化文件
│   ├── config.py             # 配置管理模块
│   ├── models.py             # 模型管理模块
│   ├── data_processor.py     # 数据处理模块
│   └── main.py               # 主应用入口文件
├── notebooks/                # Jupyter笔记本目录
│   └── 01_model_exploration.ipynb  # 模型探索笔记本
├── data/                     # 数据存储目录
├── models/                   # 模型存储目录
├── config/                   # 配置文件目录
│   └── config.json           # 配置文件示例
```

## 模块说明

### src/config.py
配置管理模块，用于管理项目中的各种配置参数，包括API密钥、模型设置等。

### src/models.py
模型管理模块，用于加载和管理各种大语言模型，包括OpenAI、Anthropic和Hugging Face模型。

### src/data_processor.py
数据处理模块，用于处理和预处理大模型应用中的数据。

### src/main.py
主应用入口文件，演示如何使用各个模块。

## 使用说明

1. 安装依赖包：
   ```
   pip install -r requirements.txt
   ```

2. 复制环境变量配置文件：
   ```
   cp .env.example .env
   ```
   然后在.env文件中填入您的实际API密钥。

3. 运行主程序：
   ```
   python -m src.main
   ```

4. 使用Jupyter笔记本进行交互式开发：
   ```
   jupyter notebook
   ```