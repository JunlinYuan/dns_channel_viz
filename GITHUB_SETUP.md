# GitHub Repository Setup Guide

This guide helps you publish the DNS Turbulence Visualization tool to GitHub.

## Pre-Publication Checklist

**Files to include in GitHub repository:**
- [x] `postpro.ipynb` - Main Jupyter notebook
- [x] `README.md` - Project documentation
- [x] `requirements.txt` - Python dependencies
- [x] `LICENSE` - MIT License
- [x] `.gitignore` - Exclude large data files
- [x] `INSTRUCTOR_GUIDE.md` - Teaching guide
- [x] `CONTRIBUTING.md` - Contribution guidelines
- [x] `verify_data.py` - Data integrity checker
- [x] `screenshot.png` - Sample visualization

**Files to EXCLUDE (too large, kept on Dropbox):**
- [ ] `Snap/` directory (~3.8 GB HDF5 files)
- [ ] `turbulence_viz.zip` (~3.6 GB)

**Repository metadata to configure:**
- Repository name: `dns-turbulence-viz` (or your preference)
- Description: "Interactive Jupyter notebook for visualizing DNS turbulent channel flow data - educational tool for fluid mechanics courses"
- Topics: `turbulence`, `cfd`, `education`, `dns`, `jupyter-notebook`, `fluid-mechanics`, `visualization`
- License: MIT

## Step-by-Step GitHub Creation

### Method 1: GitHub Web Interface

1. **Create repository on GitHub**
   - Go to https://github.com/new
   - Repository name: `dns-turbulence-viz`
   - Description: "Interactive DNS turbulence visualization for education"
   - Public repository (for educational use)
   - Don't initialize with README (we have one)

2. **Initialize local git repository**
   ```bash
   cd "/Users/junlin/Library/CloudStorage/Dropbox/Work/Research/Projects/MSU_data_machine/msu_data_machine_report/education_work"

   git init
   git add README.md LICENSE requirements.txt .gitignore
   git add postpro.ipynb screenshot.png verify_data.py
   git add INSTRUCTOR_GUIDE.md CONTRIBUTING.md
   git commit -m "Initial commit: DNS turbulence visualization tool

   - Interactive Jupyter notebook for educational use
   - Developed at MSU for ME830 course
   - Includes instructor guide and contribution guidelines
   - Dataset hosted separately on Dropbox"
   ```

3. **Connect to GitHub and push**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/dns-turbulence-viz.git
   git branch -M main
   git push -u origin main
   ```

### Method 2: GitHub CLI (if installed)

```bash
cd "/Users/junlin/Library/CloudStorage/Dropbox/Work/Research/Projects/MSU_data_machine/msu_data_machine_report/education_work"

# Create repository
gh repo create dns-turbulence-viz --public --source=. --remote=origin

# Add files
git add README.md LICENSE requirements.txt .gitignore
git add postpro.ipynb screenshot.png verify_data.py
git add INSTRUCTOR_GUIDE.md CONTRIBUTING.md

# Commit and push
git commit -m "Initial commit: DNS turbulence visualization tool"
git push -u origin main
```

## Post-Publication Setup

### 1. Configure Repository Settings

**On GitHub repository page:**
- Go to Settings → General
- Features: Enable Issues, Discussions (optional)
- Pull Requests: Enable pull requests
- Add topics: `turbulence`, `cfd`, `education`, `dns`, `jupyter-notebook`

### 2. Add Repository Description

**About section (top right):**
- Description: "Interactive Jupyter notebook for visualizing DNS turbulent channel flow - educational tool for fluid mechanics"
- Website: [Your lab website]
- Topics: `turbulence`, `cfd`, `education`, `fluid-mechanics`, `visualization`, `jupyter-notebook`

### 3. Create Release (Optional)

**First release:**
- Tag: `v1.0.0`
- Title: "Initial Educational Release"
- Description:
  ```
  DNS Turbulent Channel Flow Visualization Tool

  Educational resource developed at Michigan State University for ME830 course.

  Features:
  - Interactive Jupyter notebook for DNS data visualization
  - Process 87 HDF5 snapshots (~3.8 GB) of Re_τ=180 channel flow
  - Generate contour plots and animations of turbulent structures
  - Minimal coding background required

  Dataset: Available via Dropbox (link in README)
  License: MIT
  ```

### 4. Enable GitHub Pages (Optional)

**For documentation website:**
- Settings → Pages
- Source: Deploy from branch `main`
- Folder: `/docs` (if you create docs folder) or `/` (for README)
- This creates: `https://YOUR_USERNAME.github.io/dns-turbulence-viz/`

## Updating README with Actual URLs

**After creating repository, update README.md with:**

```markdown
### Installation

1. Clone this repository:
\`\`\`bash
git clone https://github.com/YOUR_USERNAME/dns-turbulence-viz.git
cd dns-turbulence-viz
\`\`\`
```

**Replace placeholders:**
- `[YOUR_USERNAME]` → Your GitHub username
- `[repository URL]` → `https://github.com/YOUR_USERNAME/dns-turbulence-viz`

## Verification

**Check that repository:**
- [ ] README displays correctly on GitHub homepage
- [ ] License file recognized (MIT badge appears)
- [ ] .gitignore excludes Snap/ folder (verify with `git status`)
- [ ] Screenshot image displays in README
- [ ] All documentation files (INSTRUCTOR_GUIDE, CONTRIBUTING) accessible
- [ ] Topics/tags configured for discoverability
- [ ] Dropbox link in README works

## Next Steps

**Promote the repository:**
1. Share with ME830 students
2. Add to MSU Data Machine project documentation
3. Submit to educational resources lists:
   - Journal of Open Source Education (JOSE)
   - NumFOCUS education resources
   - CFD Online educational tools section

**Ongoing maintenance:**
- Monitor issues and PRs
- Update dependencies in requirements.txt periodically
- Add new features based on user feedback
- Document successful deployments in other courses

## Example Repository URLs

**After creation, your repository will be accessible at:**
- Repository: `https://github.com/YOUR_USERNAME/dns-turbulence-viz`
- Clone URL: `https://github.com/YOUR_USERNAME/dns-turbulence-viz.git`
- Issues: `https://github.com/YOUR_USERNAME/dns-turbulence-viz/issues`
- Releases: `https://github.com/YOUR_USERNAME/dns-turbulence-viz/releases`

---

**Ready to publish?** Follow the steps above and the DNS turbulence visualization tool will be available to educators worldwide!
