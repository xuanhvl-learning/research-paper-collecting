#!/usr/bin/env python3
"""
PubMed Collector - Thu thập bài báo từ PubMed
Sử dụng E-utilities API - Miễn phí, không cần API key!
"""

import requests
import time
import xml.etree.ElementTree as ET
from typing import List, Dict
from datetime import datetime, timedelta


class PubMedCollector:
    """Collector cho PubMed - 35+ triệu bài báo y sinh"""

    def __init__(self):
        self.search_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
        self.fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        self.session = requests.Session()

    def search(self, query: str, max_results: int = 100, days_back: int = 7) -> List[Dict]:
        """
        Tìm kiếm bài báo trên PubMed

        Args:
            query: Từ khóa tìm kiếm
            max_results: Số lượng kết quả tối đa
            days_back: Số ngày quay lại từ hôm nay

        Returns:
            List of papers
        """
        papers = []

        # Step 1: Search để lấy PMIDs
        pmids = self._search_pmids(query, max_results, days_back)

        if not pmids:
            print(f"⚠️  PubMed: No results for '{query}'")
            return papers

        # Step 2: Fetch chi tiết từng bài
        papers = self._fetch_details(pmids)

        print(f"✅ PubMed: Found {len(papers)} papers for '{query}'")
        return papers

    def _search_pmids(self, query: str, max_results: int, days_back: int) -> List[str]:
        """Tìm kiếm và lấy danh sách PMIDs"""
        params = {
            'db': 'pubmed',
            'term': query,
            'retmax': max_results,
            'retmode': 'json',
            'sort': 'pub_date',
            'reldate': days_back  # Số ngày gần đây
        }

        try:
            response = self.session.get(self.search_url, params=params, timeout=30)
            response.raise_for_status()

            data = response.json()
            pmids = data.get('esearchresult', {}).get('idlist', [])

            time.sleep(0.34)  # Rate limit: 3 requests/second
            return pmids

        except Exception as e:
            print(f"❌ PubMed search error: {e}")
            return []

    def _fetch_details(self, pmids: List[str]) -> List[Dict]:
        """Lấy chi tiết bài báo từ PMIDs"""
        if not pmids:
            return []

        papers = []

        # Fetch theo batch (200 papers mỗi lần)
        batch_size = 200
        for i in range(0, len(pmids), batch_size):
            batch_pmids = pmids[i:i+batch_size]

            params = {
                'db': 'pubmed',
                'id': ','.join(batch_pmids),
                'retmode': 'xml'
            }

            try:
                response = self.session.get(self.fetch_url, params=params, timeout=60)
                response.raise_for_status()

                # Parse XML
                root = ET.fromstring(response.content)

                for article in root.findall('.//PubmedArticle'):
                    paper = self._parse_article(article)
                    if paper:
                        papers.append(paper)

                time.sleep(0.34)  # Rate limit

            except Exception as e:
                print(f"❌ PubMed fetch error: {e}")

        return papers

    def _parse_article(self, article: ET.Element) -> Dict:
        """Parse PubMed XML article"""
        try:
            # Title
            title_elem = article.find('.//ArticleTitle')
            title = title_elem.text if title_elem is not None else ''

            # Authors
            authors = []
            for author in article.findall('.//Author'):
                last_name = author.find('LastName')
                fore_name = author.find('ForeName')
                if last_name is not None and fore_name is not None:
                    authors.append(f"{fore_name.text} {last_name.text}")

            # Year
            year_elem = article.find('.//PubDate/Year')
            year = int(year_elem.text) if year_elem is not None else None

            # Journal
            journal_elem = article.find('.//Journal/Title')
            journal = journal_elem.text if journal_elem is not None else ''

            # Abstract
            abstract_parts = article.findall('.//AbstractText')
            abstract = ' '.join([a.text for a in abstract_parts if a.text])

            # PMID
            pmid_elem = article.find('.//PMID')
            pmid = pmid_elem.text if pmid_elem is not None else ''

            # DOI
            doi = ''
            for article_id in article.findall('.//ArticleId'):
                if article_id.get('IdType') == 'doi':
                    doi = article_id.text
                    break

            # Keywords/MeSH terms
            keywords = []
            for mesh in article.findall('.//MeshHeading/DescriptorName'):
                if mesh.text:
                    keywords.append(mesh.text)

            return {
                'title': title,
                'authors': authors,
                'year': year,
                'journal': journal,
                'doi': doi,
                'url': f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                'abstract': abstract,
                'citations': 0,  # PubMed không cung cấp citation count
                'source': 'PubMed',
                'collected_date': datetime.now().isoformat(),
                'keywords': keywords,
                'pmid': pmid,
                'type': 'journal-article'
            }

        except Exception as e:
            print(f"⚠️  PubMed parse error: {e}")
            return None


def test_collector():
    """Test function"""
    collector = PubMedCollector()
    papers = collector.search("consumer behavior", max_results=5, days_back=30)

    print(f"\n📊 Found {len(papers)} papers")
    for i, paper in enumerate(papers[:3], 1):
        print(f"\n{i}. {paper['title']}")
        print(f"   Authors: {', '.join(paper['authors'][:3])}")
        print(f"   Journal: {paper['journal']}")
        print(f"   Year: {paper['year']}")


if __name__ == "__main__":
    test_collector()
