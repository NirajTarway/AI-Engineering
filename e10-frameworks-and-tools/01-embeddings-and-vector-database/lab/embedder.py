"""The embedding model of this lab: all-MiniLM-L6-v2 (Apache 2.0), as an ONNX file. Do not edit.

The first call downloads about 80 MB to a cache folder in your home directory; after that it
works offline, on any CPU. It is the same model as `sentence-transformers/all-MiniLM-L6-v2`,
without the need to install PyTorch.
"""
from chromadb.utils.embedding_functions import ONNXMiniLM_L6_V2

NAME = "all-MiniLM-L6-v2"
_model = None
embedded = []  # every text that was embedded, so that you can see how much work a sync does


def embed(texts):
    """A list of texts in, a list of 384 numbers per text out."""
    global _model
    if _model is None:
        _model = ONNXMiniLM_L6_V2()
    texts = list(texts)
    embedded.extend(texts)
    return [[float(x) for x in v] for v in _model(texts)] if texts else []
