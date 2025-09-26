# -*-coding: utf-8 -*-
# 先运行word_seg进行中文分词，然后再进行word_similarity
# 将word转换成Vec，然后计算相似度
from numpy import negative, positive
from gensim.models import Word2Vec
import multiprocessing

# 如果目录中有多个文件，可以使用PathLineSentences
segment_folder = 'data/segment/'
sentences = Word2Vec.PathLineSentences(segment_folder)

# 设置模型参数，进行训练
model = Word2Vec(sentences, vector_size=100, window=3, min_count=1)
print(model.wv.similarity('孙悟空', '猪八戒'))
print(model.wv.similarity('孙悟空', '孙行者'))
print(model.wv.most_similar(positive=['孙悟空', '唐僧'], negative=['孙行者']))

