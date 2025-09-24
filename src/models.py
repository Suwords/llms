"""
模型管理模块
用于加载和管理各种大语言模型
"""

from transformers import AutoTokenizer, AutoModel
import openai
import anthropic
from .config import Config

class ModelManager:
    """模型管理器"""
    
    def __init__(self):
        self.config = Config()
        self.openai_client = None
        self.anthropic_client = None
        
        # 初始化API客户端
        if self.config.OPENAI_API_KEY:
            openai.api_key = self.config.OPENAI_API_KEY
            self.openai_client = openai
            
        if self.config.ANTHROPIC_API_KEY:
            self.anthropic_client = anthropic.Anthropic(api_key=self.config.ANTHROPIC_API_KEY)
    
    def load_huggingface_model(self, model_name):
        """加载Hugging Face模型"""
        try:
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModel.from_pretrained(model_name)
            return tokenizer, model
        except Exception as e:
            print(f"加载Hugging Face模型时出错: {e}")
            return None, None
    
    def call_openai_model(self, prompt, model_name=None):
        """调用OpenAI模型"""
        if not self.openai_client:
            raise ValueError("OpenAI API密钥未配置")
            
        if model_name is None:
            model_name = self.config.DEFAULT_MODEL
            
        try:
            response = self.openai_client.ChatCompletion.create(
                model=model_name,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"调用OpenAI模型时出错: {e}")
            return None
    
    def call_anthropic_model(self, prompt, model_name="claude-2"):
        """调用Anthropic模型"""
        if not self.anthropic_client:
            raise ValueError("Anthropic API密钥未配置")
            
        try:
            response = self.anthropic_client.completions.create(
                model=model_name,
                prompt=f"\n\nHuman: {prompt}\n\nAssistant:",
                max_tokens_to_sample=1000
            )
            return response.completion
        except Exception as e:
            print(f"调用Anthropic模型时出错: {e}")
            return None