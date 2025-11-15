#!/usr/bin/env python3
"""
arXiv Collector - Thu thập preprints từ arXiv
API miễn phí, không cần authentication!
"""

import requests
import time
import xml.etree.ElementTree as ET
from typing import List, Dict
from datetime import datetime, timedelta
from urllib.parse import urlencode


class ArXivCollector:
    """Collector cho arXiv - 2+ triệu preprints"""

    def __init__(self):
        self.base_url = "http://export.arxiv.org/api/query"
        self.session = requests.Session()

    def search(self, query: str, max_results: int = 100, days_back: int = 7) -> List[Dict]:
        """
        Tìm kiếm preprints trên arXiv

        Args:
            query: Từ khóa tìm kiếm
            max_results: Số lượng kết quả tối đa
            days_back: Số ngày quay lại từ hôm nay (arXiv không hỗ trợ date filter)

        Returns:
            List of papers
        """
        papers = []

        # arXiv categories liên quan đến behavioral science
        categories = [
            'q-bio.NC',  # Neurons and Cognition
            'cs.CY',     # Computers and Society
            'econ.GN',   # General Economics
            'stat.AP'    # Applications
        ]

        # Build search query
        search_query = f'all:{query}'

        params = {
            'search_query': search_query,
            'start': 0,
            'max_results': max_results,
            'sortBy': 'submittedDate',
            'sortOrder': 'descending'
        }

        try:
            response = self.session.get(self.base_url, params=params, timeout=30)
            response.raise_for_status()

            # Parse XML
            root = ET.fromstring(response.content)

            # Namespace
            ns = {'atom': 'http://www.w3.org/2005/Atom'}

            for entry in root.findall('atom:entry', ns):
                paper = self._parse_entry(entry, ns)
                if paper and self._is_recent(paper, days_back):
                    papers.append(paper)

            print(f"✅ arXiv: Found {len(papers)} papers for '{query}'")

        except Exception as e:
            print(f"❌ arXiv error for '{query}': {e}")

        time.sleep(3)  # Rate limiting - arXiv yêu cầu 3 giây
        return papers

    def _parse_entry(self, entry: ET.Element, ns: dict) -> Dict:
        """Parse arXiv entry"""
        try:
            # Title
            title = entry.find('atom:title', ns).text.strip().replace('\n', ' ')

            # Authors
            authors = []
            for author in entry.findall('atom:author', ns):
                name = author.find('atom:name', ns)
                if name is not None:
                    authors.append(name.text)

            # Published date
            published = entry.find('atom:published', ns).text
            year = int(published[:4])

            # Abstract
            summary = entry.find('atom:summary', ns)
            abstract = summary.text.strip().replace('\n', ' ') if summary is not None else ''

            # Categories
            categories = []
            for cat in entry.findall('atom:category', ns):
                term = cat.get('term')
                if term:
                    categories.append(term)

            # ID and URL
            arxiv_id = entry.find('atom:id', ns).text

            # DOI (nếu có)
            doi = ''
            for link in entry.findall('atom:link', ns):
                if link.get('title') == 'doi':
                    doi = link.get('href', '').replace('http://dx.doi.org/', '')

            # PDF URL
            pdf_url = ''
            for link in entry.findall('atom:link', ns):
                if link.get('type') == 'application/pdf':
                    pdf_url = link.get('href', '')

            return {
                'title': title,
                'authors': authors,
                'year': year,
                'journal': 'arXiv (preprint)',
                'doi': doi,
                'url': arxiv_id,
                'pdf_url': pdf_url,
                'abstract': abstract,
                'citations': 0,  # arXiv không cung cấp citation
                'source': 'arXiv',
                'collected_date': datetime.now().isoformat(),
                'keywords': categories,
                'type': 'preprint',
                'published_date': published
            }

        except Exception as e:
            print(f"⚠️  arXiv parse error: {e}")
            return None

    def _is_recent(self, paper: Dict, days_back: int) -> bool:
        """Kiểm tra xem bài báo có gần đây không"""
        try:
            pub_date = datetime.fromisoformat(paper['published_date'].replace('Z', '+00:00'))
            cutoff_date = datetime.now() - timedelta(days=days_back)
            return pub_date.replace(tzinfo=None) >= cutoff_date
        except:
            return True  # Nếu không parse được, giữ lại


def test_collector():
    """Test function"""
    collector = ArXivCollector()
    papers = collector.search("decision making", max_results=5, days_back=30)

    print(f"\n📊 Found {len(papers)} papers")
    for i, paper in enumerate(papers[:3], 1):
        print(f"\n{i}. {paper['title']}")
        print(f"   Authors: {', '.join(paper['authors'][:3])}")
        print(f"   Categories: {', '.join(paper['keywords'][:3])}")
        print(f"   Year: {paper['year']}")


if __name__ == "__main__":
    test_collector()
