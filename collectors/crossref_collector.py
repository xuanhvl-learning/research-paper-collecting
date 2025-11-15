#!/usr/bin/env python3
"""
CrossRef Collector - Thu thập bài báo từ CrossRef API
Không cần API key - hoàn toàn miễn phí!
"""

import requests
import time
from typing import List, Dict
from datetime import datetime, timedelta


class CrossRefCollector:
    """Collector cho CrossRef - 130+ triệu bài báo"""

    def __init__(self):
        self.base_url = "https://api.crossref.org/works"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'ResearchPaperCollector/1.0 (mailto:research@example.com)'
        })

    def search(self, query: str, max_results: int = 100, days_back: int = 7) -> List[Dict]:
        """
        Tìm kiếm bài báo trên CrossRef

        Args:
            query: Từ khóa tìm kiếm
            max_results: Số lượng kết quả tối đa
            days_back: Số ngày quay lại từ hôm nay

        Returns:
            List of papers
        """
        papers = []

        # Tính ngày bắt đầu
        from_date = (datetime.now() - timedelta(days=days_back)).strftime('%Y-%m-%d')

        params = {
            'query': query,
            'filter': f'from-pub-date:{from_date}',
            'rows': min(max_results, 100),
            'sort': 'published',
            'order': 'desc'
        }

        try:
            response = self.session.get(self.base_url, params=params, timeout=30)
            response.raise_for_status()

            data = response.json()
            items = data.get('message', {}).get('items', [])

            for item in items:
                paper = self._parse_paper(item)
                if paper:
                    papers.append(paper)

            print(f"✅ CrossRef: Found {len(papers)} papers for '{query}'")

        except Exception as e:
            print(f"❌ CrossRef error for '{query}': {e}")

        time.sleep(1)  # Rate limiting
        return papers

    def _parse_paper(self, item: Dict) -> Dict:
        """Parse CrossRef item thành format chuẩn"""
        try:
            # Lấy ngày xuất bản
            pub_date = item.get('published-print') or item.get('published-online') or item.get('created')
            if pub_date and 'date-parts' in pub_date:
                date_parts = pub_date['date-parts'][0]
                if len(date_parts) >= 3:
                    year, month, day = date_parts[:3]
                elif len(date_parts) == 2:
                    year, month, day = date_parts[0], date_parts[1], 1
                else:
                    year, month, day = date_parts[0], 1, 1
            else:
                year = None

            # Lấy tác giả
            authors = []
            for author in item.get('author', []):
                given = author.get('given', '')
                family = author.get('family', '')
                if given or family:
                    authors.append(f"{given} {family}".strip())

            # Lấy DOI và URL
            doi = item.get('DOI', '')
            url = f"https://doi.org/{doi}" if doi else item.get('URL', '')

            return {
                'title': item.get('title', [''])[0],
                'authors': authors,
                'year': year,
                'journal': item.get('container-title', [''])[0] if item.get('container-title') else '',
                'doi': doi,
                'url': url,
                'abstract': item.get('abstract', ''),
                'citations': item.get('is-referenced-by-count', 0),
                'source': 'CrossRef',
                'collected_date': datetime.now().isoformat(),
                'keywords': item.get('subject', []),
                'type': item.get('type', ''),
                'publisher': item.get('publisher', '')
            }
        except Exception as e:
            print(f"⚠️  Parse error: {e}")
            return None


def test_collector():
    """Test function"""
    collector = CrossRefCollector()
    papers = collector.search("behavioral economics", max_results=5, days_back=30)

    print(f"\n📊 Found {len(papers)} papers")
    for i, paper in enumerate(papers[:3], 1):
        print(f"\n{i}. {paper['title']}")
        print(f"   Authors: {', '.join(paper['authors'][:3])}")
        print(f"   Journal: {paper['journal']}")
        print(f"   Year: {paper['year']}")


if __name__ == "__main__":
    test_collector()
