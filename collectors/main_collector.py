#!/usr/bin/env python3
"""
Main Research Paper Collector
Orchestrates all collectors and saves results
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import List, Dict

from crossref_collector import CrossRefCollector
from pubmed_collector import PubMedCollector
from arxiv_collector import ArXivCollector


class ResearchCollector:
    """Main collector orchestrating all sources"""

    def __init__(self, config_path: str = "config.json"):
        """
        Initialize collector with configuration

        Args:
            config_path: Path to configuration file
        """
        self.config = self._load_config(config_path)
        self.collectors = {
            'crossref': CrossRefCollector(),
            'pubmed': PubMedCollector(),
            'arxiv': ArXivCollector()
        }

        # Create data directory
        self.data_dir = Path(__file__).parent.parent / "data"
        self.data_dir.mkdir(exist_ok=True)

    def _load_config(self, config_path: str) -> Dict:
        """Load configuration from file"""
        config_file = Path(__file__).parent.parent / config_path

        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # Default configuration
            return {
                "research_areas": [
                    {
                        "name": "Behavioral Science",
                        "keywords": ["behavioral science", "decision making", "cognitive psychology"]
                    },
                    {
                        "name": "Behavioral Economics",
                        "keywords": ["behavioral economics", "nudge", "choice architecture"]
                    },
                    {
                        "name": "Consumer Research",
                        "keywords": ["consumer behavior", "consumer psychology", "marketing research"]
                    },
                    {
                        "name": "Sensory Science",
                        "keywords": ["sensory evaluation", "taste perception", "food preference"]
                    }
                ],
                "sources": ["crossref", "pubmed", "arxiv"],
                "max_results_per_keyword": 50,
                "days_back": 7
            }

    def collect_all(self) -> Dict[str, List[Dict]]:
        """
        Collect papers from all sources for all research areas

        Returns:
            Dictionary mapping area names to lists of papers
        """
        print("\n" + "="*60)
        print("🚀 STARTING RESEARCH PAPER COLLECTION")
        print("="*60 + "\n")

        all_results = {}

        for area in self.config['research_areas']:
            area_name = area['name']
            keywords = area['keywords']

            print(f"\n📚 Collecting for: {area_name}")
            print(f"   Keywords: {', '.join(keywords)}")

            area_papers = []

            for keyword in keywords:
                print(f"\n  🔍 Searching: '{keyword}'")

                for source_name in self.config['sources']:
                    if source_name not in self.collectors:
                        continue

                    collector = self.collectors[source_name]

                    try:
                        papers = collector.search(
                            query=keyword,
                            max_results=self.config['max_results_per_keyword'],
                            days_back=self.config['days_back']
                        )

                        # Add metadata
                        for paper in papers:
                            paper['research_area'] = area_name
                            paper['search_keyword'] = keyword

                        area_papers.extend(papers)

                    except Exception as e:
                        print(f"     ❌ Error with {source_name}: {e}")

            # Remove duplicates (by DOI or title)
            area_papers = self._deduplicate(area_papers)

            all_results[area_name] = area_papers

            print(f"\n   ✅ Total for {area_name}: {len(area_papers)} papers")

        return all_results

    def _deduplicate(self, papers: List[Dict]) -> List[Dict]:
        """Remove duplicate papers"""
        seen_dois = set()
        seen_titles = set()
        unique_papers = []

        for paper in papers:
            doi = paper.get('doi', '').strip().lower()
            title = paper.get('title', '').strip().lower()

            # Skip if duplicate DOI
            if doi and doi in seen_dois:
                continue

            # Skip if duplicate title
            if title and title in seen_titles:
                continue

            # Add to unique list
            unique_papers.append(paper)

            if doi:
                seen_dois.add(doi)
            if title:
                seen_titles.add(title)

        return unique_papers

    def save_results(self, results: Dict[str, List[Dict]]):
        """Save results to JSON files"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        date_str = datetime.now().strftime('%Y-%m-%d')

        # Save by research area
        for area_name, papers in results.items():
            # Sanitize filename
            safe_name = area_name.lower().replace(' ', '_').replace('&', 'and')

            filename = f"{safe_name}_{date_str}.json"
            filepath = self.data_dir / filename

            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(papers, f, indent=2, ensure_ascii=False)

            print(f"   💾 Saved: {filename} ({len(papers)} papers)")

        # Save combined results
        all_papers = []
        for papers in results.values():
            all_papers.extend(papers)

        combined_file = self.data_dir / f"all_papers_{date_str}.json"
        with open(combined_file, 'w', encoding='utf-8') as f:
            json.dump(all_papers, f, indent=2, ensure_ascii=False)

        print(f"\n   💾 Saved combined: all_papers_{date_str}.json ({len(all_papers)} papers)")

        # Save latest.json for dashboard
        latest_file = self.data_dir / "latest.json"
        with open(latest_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': datetime.now().isoformat(),
                'total_papers': len(all_papers),
                'by_area': {area: len(papers) for area, papers in results.items()},
                'papers': all_papers[:100]  # Only 100 most recent for dashboard
            }, f, indent=2, ensure_ascii=False)

    def print_summary(self, results: Dict[str, List[Dict]]):
        """Print collection summary"""
        print("\n" + "="*60)
        print("📊 COLLECTION SUMMARY")
        print("="*60)

        total = 0
        for area_name, papers in results.items():
            print(f"\n{area_name}: {len(papers)} papers")

            # Count by source
            sources = {}
            for paper in papers:
                source = paper.get('source', 'Unknown')
                sources[source] = sources.get(source, 0) + 1

            for source, count in sources.items():
                print(f"  - {source}: {count}")

            total += len(papers)

        print(f"\n{'='*60}")
        print(f"TOTAL: {total} papers collected")
        print(f"{'='*60}\n")


def main():
    """Main entry point"""
    collector = ResearchCollector()

    # Collect papers
    results = collector.collect_all()

    # Save results
    print("\n💾 Saving results...")
    collector.save_results(results)

    # Print summary
    collector.print_summary(results)

    print("\n✅ Collection complete!")


if __name__ == "__main__":
    main()
