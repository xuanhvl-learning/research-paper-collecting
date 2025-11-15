# 🚀 Complete Setup Guide

This guide will walk you through setting up the Research Paper Collection System on GitHub.

## Prerequisites

- GitHub account
- Basic knowledge of git
- (Optional) Python 3.8+ for local testing

## Step-by-Step Setup

### 1. Create/Fork the Repository

**Option A: Fork this repository**
1. Click the "Fork" button on GitHub
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR-USERNAME/research-paper-collecting.git
   cd research-paper-collecting
   ```

**Option B: Create a new repository**
1. Create a new repository on GitHub
2. Clone and add files:
   ```bash
   git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
   cd YOUR-REPO
   # Copy all files from this project
   git add .
   git commit -m "Initial commit"
   git push
   ```

### 2. Enable GitHub Actions

1. Go to your repository on GitHub
2. Click on **Settings** tab
3. In the left sidebar, click **Actions** → **General**
4. Under "Actions permissions", select **Allow all actions and reusable workflows**
5. Click **Save**

### 3. Configure GitHub Pages

1. Go to **Settings** → **Pages**
2. Under "Source", select **GitHub Actions**
3. Click **Save**

Your dashboard will be available at:
`https://YOUR-USERNAME.github.io/YOUR-REPO/`

### 4. Customize Configuration

Edit `config.json` to match your research interests:

```json
{
  "research_areas": [
    {
      "name": "Your Research Area",
      "keywords": [
        "keyword 1",
        "keyword 2",
        "keyword 3"
      ]
    }
  ],
  "sources": ["crossref", "pubmed", "arxiv"],
  "max_results_per_keyword": 50,
  "days_back": 7
}
```

Commit and push your changes:
```bash
git add config.json
git commit -m "Update research configuration"
git push
```

### 5. Run the First Collection

**Option A: Manual trigger**
1. Go to **Actions** tab
2. Click **Collect Research Papers**
3. Click **Run workflow**
4. Select branch (usually `main`)
5. Click **Run workflow**

**Option B: Wait for scheduled run**
- The workflow runs automatically every day at 8:00 AM UTC
- First run will happen at the next scheduled time

### 6. Verify Everything Works

After the workflow completes:

1. **Check the Actions tab**: Workflow should show green ✓
2. **Check data folder**: Should contain `.json` files
3. **Check reports folder**: Should contain `.md` files
4. **Visit your dashboard**: Should display collected papers

### 7. Optional: Local Testing

Test the collectors locally before deploying:

```bash
# Install dependencies
pip install -r requirements.txt

# Test individual collectors
python collectors/crossref_collector.py
python collectors/pubmed_collector.py
python collectors/arxiv_collector.py

# Run full collection
python collectors/main_collector.py

# Generate reports
python collectors/report_generator.py
```

## Troubleshooting

### Workflow fails with "Permission denied"

**Solution**: Enable workflow permissions
1. Settings → Actions → General
2. Scroll to "Workflow permissions"
3. Select "Read and write permissions"
4. Click Save

### No data appears on dashboard

**Possible causes**:
- Collection hasn't run yet → Manually trigger workflow
- GitHub Pages not enabled → Check Pages settings
- Data path incorrect → Verify `web/index.html` points to `../data/latest.json`

### Rate limiting errors

**Solutions**:
- Reduce `max_results_per_keyword` in config.json
- Increase delays in collector scripts
- Use fewer keywords

### Papers not relevant

**Solutions**:
- Refine keywords in config.json
- Add more specific search terms
- Consider using fewer, more targeted keywords

## Advanced Configuration

### Change Collection Schedule

Edit `.github/workflows/collect-papers.yml`:

```yaml
on:
  schedule:
    - cron: '0 8 * * *'  # Change this line
```

Examples:
- `0 8 * * *` - Daily at 8:00 AM UTC
- `0 8 * * 1` - Weekly on Monday at 8:00 AM UTC
- `0 */6 * * *` - Every 6 hours

Use [crontab.guru](https://crontab.guru/) to create custom schedules.

### Add More Research Areas

Edit `config.json`:

```json
{
  "research_areas": [
    {
      "name": "New Area",
      "keywords": ["keyword1", "keyword2"]
    }
  ]
}
```

### Customize Dashboard

Edit `web/index.html` to:
- Change colors and styling
- Add new filters
- Modify paper display format
- Add charts and visualizations

## Next Steps

1. ✅ Star this repository
2. ✅ Customize for your research
3. ✅ Share with colleagues
4. ✅ Contribute improvements

## Need Help?

- [Open an issue](https://github.com/xuanhvl-learning/research-paper-collecting/issues)
- Check [existing issues](https://github.com/xuanhvl-learning/research-paper-collecting/issues)
- Read the [main README](../README.md)

---

Happy researching! 🎓
