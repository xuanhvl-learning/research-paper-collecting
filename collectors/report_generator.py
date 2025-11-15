#!/usr/bin/env python3
"""
Report Generator - Tạo báo cáo từ dữ liệu đã thu thập
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List
from collections import Counter


class ReportGenerator:
    """Generate reports from collected papers"""

    def __init__(self):
        self.data_dir = Path(__file__).parent.parent / "data"
        self.reports_dir = Path(__file__).parent.parent / "reports"
        self.reports_dir.mkdir(exist_ok=True)

    def generate_daily_report(self):
        """Generate daily markdown report"""
        # Load latest data
        latest_file = self.data_dir / "latest.json"

        if not latest_file.exists():
            print("⚠️  No data found. Run collector first!")
            return

        with open(latest_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        papers = data.get('papers', [])
        by_area = data.get('by_area', {})

        # Generate report
        date_str = datetime.now().strftime('%Y-%m-%d')
        report_file = self.reports_dir / f"daily_{date_str}.md"

        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(f"# Research Papers Daily Report\n\n")
            f.write(f"**Date:** {date_str}\n\n")
            f.write(f"**Last Updated:** {data.get('last_updated', 'N/A')}\n\n")

            # Summary
            f.write(f"## Summary\n\n")
            f.write(f"Total papers collected: **{data.get('total_papers', 0)}**\n\n")

            # By area
            f.write(f"### By Research Area\n\n")
            for area, count in sorted(by_area.items(), key=lambda x: x[1], reverse=True):
                f.write(f"- **{area}**: {count} papers\n")

            # By source
            sources = Counter(p.get('source', 'Unknown') for p in papers)
            f.write(f"\n### By Source\n\n")
            for source, count in sources.most_common():
                f.write(f"- **{source}**: {count} papers\n")

            # Top papers by citations
            f.write(f"\n## Top Papers (by citations)\n\n")
            top_papers = sorted(papers, key=lambda x: x.get('citations', 0), reverse=True)[:10]

            for i, paper in enumerate(top_papers, 1):
                f.write(f"### {i}. {paper.get('title', 'N/A')}\n\n")
                f.write(f"- **Authors:** {', '.join(paper.get('authors', [])[:3])}\n")
                f.write(f"- **Journal:** {paper.get('journal', 'N/A')}\n")
                f.write(f"- **Year:** {paper.get('year', 'N/A')}\n")
                f.write(f"- **Citations:** {paper.get('citations', 0)}\n")
                f.write(f"- **Source:** {paper.get('source', 'N/A')}\n")
                if paper.get('url'):
                    f.write(f"- **URL:** [{paper.get('url')}]({paper.get('url')})\n")
                f.write(f"\n")

            # Recent papers
            f.write(f"\n## Recent Papers\n\n")
            recent = sorted(papers, key=lambda x: x.get('collected_date', ''), reverse=True)[:20]

            for paper in recent:
                f.write(f"- **{paper.get('title', 'N/A')}**\n")
                f.write(f"  - {', '.join(paper.get('authors', [])[:2])} et al.\n")
                f.write(f"  - {paper.get('journal', 'N/A')} ({paper.get('year', 'N/A')})\n")
                if paper.get('url'):
                    f.write(f"  - [Link]({paper.get('url')})\n")
                f.write(f"\n")

        print(f"✅ Daily report generated: {report_file}")

        # Also generate README for reports
        self._generate_reports_index()

    def _generate_reports_index(self):
        """Generate index of all reports"""
        reports = sorted(self.reports_dir.glob("daily_*.md"), reverse=True)

        index_file = self.reports_dir / "README.md"

        with open(index_file, 'w', encoding='utf-8') as f:
            f.write("# Research Paper Collection Reports\n\n")
            f.write("This folder contains automated daily reports of collected research papers.\n\n")
            f.write("## Available Reports\n\n")

            for report in reports:
                date = report.stem.replace('daily_', '')
                f.write(f"- [{date}]({report.name})\n")

        print(f"✅ Reports index updated: {index_file}")


def main():
    """Main entry point"""
    generator = ReportGenerator()
    generator.generate_daily_report()


if __name__ == "__main__":
    main()
