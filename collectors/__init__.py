"""
Research Paper Collectors Package
"""

from .crossref_collector import CrossRefCollector
from .pubmed_collector import PubMedCollector
from .arxiv_collector import ArXivCollector

__all__ = [
    'CrossRefCollector',
    'PubMedCollector',
    'ArXivCollector'
]
