# 📚 Research Paper Collection System

> Automated research paper collection from CrossRef, PubMed, and arXiv with GitHub Actions

[![Collect Papers](https://github.com/xuanhvl-learning/research-paper-collecting/actions/workflows/collect-papers.yml/badge.svg)](https://github.com/xuanhvl-learning/research-paper-collecting/actions/workflows/collect-papers.yml)
[![Deploy Dashboard](https://github.com/xuanhvl-learning/research-paper-collecting/actions/workflows/deploy-dashboard.yml/badge.svg)](https://github.com/xuanhvl-learning/research-paper-collecting/actions/workflows/deploy-dashboard.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🌟 Features

- **🤖 Fully Automated**: GitHub Actions runs daily at 8:00 AM UTC
- **🌐 Multiple Sources**:
  - CrossRef (130+ million scholarly articles)
  - PubMed (35+ million biomedical papers)
  - arXiv (2+ million preprints)
- **🎯 Research Areas**:
  - Behavioral Science
  - Behavioral Economics
  - Consumer Research
  - Sensory Science
  - Food Science
  - Market Research
- **📊 Beautiful Dashboard**: Live dashboard on GitHub Pages
- **📈 Automatic Reports**: Daily markdown reports with statistics
- **🔍 Smart Filtering**: Filter by area, source, and search terms
- **💯 Free & Open Source**: No API keys required!

## 🚀 Quick Start

### Option 1: Use GitHub Actions (Recommended)

1. **Fork or Clone this repository**
2. **Enable GitHub Actions** in your repository settings
3. **Enable GitHub Pages**:
   - Go to Settings → Pages
   - Source: GitHub Actions
4. **Run manually** or wait for the daily schedule:
   - Go to Actions → Collect Research Papers → Run workflow

That's it! The system will automatically:
- ✅ Collect papers daily
- ✅ Generate reports
- ✅ Update the dashboard
- ✅ Commit results to your repo

### Option 2: Run Locally

```bash
# Clone the repository
git clone https://github.com/xuanhvl-learning/research-paper-collecting.git
cd research-paper-collecting

# Install dependencies
pip install -r requirements.txt

# Run the collector
python collectors/main_collector.py

# Generate reports
python collectors/report_generator.py
```

## 📂 Project Structure

```
research-paper-collecting/
├── .github/
│   ├── workflows/
│   │   ├── collect-papers.yml      # Daily collection workflow
│   │   └── deploy-dashboard.yml    # Dashboard deployment
│   └── ISSUE_TEMPLATE/             # Issue templates
├── collectors/
│   ├── crossref_collector.py       # CrossRef API integration
│   ├── pubmed_collector.py         # PubMed E-utilities
│   ├── arxiv_collector.py          # arXiv API
│   ├── main_collector.py           # Main orchestrator
│   └── report_generator.py         # Report generation
├── data/                            # Collected papers (JSON)
├── reports/                         # Daily reports (Markdown)
├── web/                            # Dashboard (GitHub Pages)
│   └── index.html                  # Main dashboard
├── config.json                      # Configuration file
├── requirements.txt                 # Python dependencies
└── README.md                       # This file
```

## ⚙️ Configuration

Edit `config.json` to customize:

```json
{
  "research_areas": [
    {
      "name": "Your Research Area",
      "keywords": ["keyword1", "keyword2"]
    }
  ],
  "sources": ["crossref", "pubmed", "arxiv"],
  "max_results_per_keyword": 50,
  "days_back": 7
}
```

### Available Options

- `research_areas`: List of research areas with keywords
- `sources`: Which APIs to use (`crossref`, `pubmed`, `arxiv`)
- `max_results_per_keyword`: Maximum papers per keyword (default: 50)
- `days_back`: How many days back to search (default: 7)

## 📊 Dashboard

The dashboard is automatically deployed to GitHub Pages and provides:

- **Real-time Statistics**: Total papers, areas, sources
- **Smart Filters**: Filter by research area, source
- **Search**: Search by title or authors
- **Paper Details**: Title, authors, journal, year, citations
- **Direct Links**: Click to read papers

**View your dashboard at**: `https://xuanhvl-learning.github.io/research-paper-collecting/`

## 📖 Data Format

Papers are saved in JSON format with the following structure:

```json
{
  "title": "Paper Title",
  "authors": ["Author 1", "Author 2"],
  "year": 2024,
  "journal": "Journal Name",
  "doi": "10.xxxx/xxxxx",
  "url": "https://doi.org/...",
  "abstract": "Abstract text...",
  "citations": 42,
  "source": "CrossRef",
  "research_area": "Behavioral Science",
  "keywords": ["keyword1", "keyword2"],
  "collected_date": "2024-11-15T08:00:00"
}
```

## 🔄 Automation

### GitHub Actions Workflows

**Daily Collection** (`collect-papers.yml`)
- Runs daily at 8:00 AM UTC
- Can be triggered manually
- Collects papers from all sources
- Generates reports
- Commits results automatically

**Dashboard Deployment** (`deploy-dashboard.yml`)
- Runs when data is updated
- Deploys to GitHub Pages
- Updates dashboard automatically

### Schedule Customization

To change the collection schedule, edit `.github/workflows/collect-papers.yml`:

```yaml
on:
  schedule:
    - cron: '0 8 * * *'  # Change to your preferred time
```

[Cron syntax reference](https://crontab.guru/)

## 📈 Reports

Daily reports are automatically generated in `reports/` and include:

- Summary statistics
- Papers by research area
- Papers by source
- Top papers by citations
- Recent papers

View reports in the `reports/` folder or on GitHub.

## 🛠️ Development

### Adding a New Data Source

1. Create a new collector in `collectors/`
2. Implement the `search()` method
3. Return papers in the standard format
4. Add to `main_collector.py`

### Testing Locally

```bash
# Test individual collectors
python collectors/crossref_collector.py
python collectors/pubmed_collector.py
python collectors/arxiv_collector.py

# Test main collector
python collectors/main_collector.py

# Generate reports
python collectors/report_generator.py
```

## 📝 API Documentation

### CrossRef
- **API**: https://api.crossref.org
- **Docs**: https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- **No API key required**

### PubMed
- **API**: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
- **Docs**: https://www.ncbi.nlm.nih.gov/books/NBK25501/
- **No API key required** (rate limited to 3 requests/second)

### arXiv
- **API**: http://export.arxiv.org/api/
- **Docs**: https://arxiv.org/help/api/
- **No API key required** (rate limited to 1 request/3 seconds)

## 🤝 Contributing

Contributions are welcome! Please feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [CrossRef](https://www.crossref.org/) for providing free access to metadata
- [PubMed](https://pubmed.ncbi.nlm.nih.gov/) for biomedical literature
- [arXiv](https://arxiv.org/) for open access preprints
- GitHub Actions for automation platform
- GitHub Pages for hosting

## 📧 Contact

For questions or suggestions, please [open an issue](https://github.com/xuanhvl-learning/research-paper-collecting/issues).

---

**Made with ❤️ for researchers**

⭐ Star this repo if you find it useful!
