# -*- coding: utf-8 -*-
"""文本清洗组件，供任务三最终 Pipeline 序列化使用。"""

import html
import re

from sklearn.base import BaseEstimator, TransformerMixin


def clean_text(text):
    text = html.unescape(str(text))
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


class TextCleaner(BaseEstimator, TransformerMixin):
    """把原始影评文本转成清洗后的文本列表。"""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return [clean_text(item) for item in X]
