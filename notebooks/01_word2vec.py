import os
import sys

# 获取当前脚本所在目录
current_dir = os.path.dirname(os.path.abspath(__file__))
# 项目根目录是当前目录的上一级
project_root = os.path.abspath(os.path.join(current_dir, '..'))

# 确保项目根目录在 sys.path 的最前面
sys.path.insert(0, project_root)

# 对txt文件进行中文分词
import jieba
import os
from utils import files_processing

# 源文件目录
source_folder = 'data/source/'
segement_folder = 'data/segment/'

# 字词分割，对整个文件内容进行字词分割
def segment_lines(file_list, segment_out_dir, stopwords=[]):
    for i, file in enumerate(file_list):
        segment_out_name = os.path.join(segment_out_dir, 'segment_{}.txt'.format(i))
        with open(file, 'rb') as f:
            document = f.read()
            document_cut = jieba.cut(document)
            sentence_segment = ' '.join(word for word in document_cut if word not in stopwords)
            with open(segment_out_name, 'wb') as f2:
                f2.write(sentence_segment.encode('utf-8'))

# 对source中的txt文件进行分词，输出到segment目录中
file_list=files_processing.get_files_list(source_folder, postfix='*.txt')
segment_lines(file_list, segement_folder)