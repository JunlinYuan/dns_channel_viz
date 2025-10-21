# Instructor Guide: DNS Turbulence Visualization for Educational Use

## Overview for Educators

This guide helps instructors integrate DNS turbulence visualization into fluid mechanics courses. The tool was successfully deployed in ME830 (graduate fluid mechanics, MSU, Fall 2024) with students having minimal computational background.

## Course Integration Strategy

### Prerequisite Lectures

**Before deploying the notebook, cover these concepts:**

1. **Computational Fluid Dynamics Basics**
   - Staggered grid arrangements in DNS solvers
   - Why DNS resolves all scales (vs. LES, RANS)
   - Computational cost and data output sizes

2. **Turbulence Fundamentals**
   - Reynolds decomposition: mean + fluctuating components
   - Coherent structures in wall-bounded turbulence
   - Velocity streaks, ejection/sweep events
   - Wall-normal organization of turbulent flows

3. **Reynolds Number Concepts**
   - Friction Reynolds number Re_τ definition
   - Re_τ = 180 regime (fully turbulent but computationally tractable)

### Learning Objectives

After completing the notebook exercise, students should be able to:

- [ ] Process multi-file HDF5 datasets programmatically
- [ ] Understand staggered vs. collocated grid data
- [ ] Extract 2D slices from 3D simulation data
- [ ] Generate publication-quality contour visualizations
- [ ] Identify coherent turbulent structures in velocity fields
- [ ] Connect theoretical concepts (Reynolds decomposition) to visual evidence
- [ ] Modify Python visualization code to explore different features

## Deployment Options

### Option 1: Distributed Zip File (Recommended)

**Pros:** Students work on personal laptops, no HPC accounts needed

**Setup:**
1. Download data from Dropbox link
2. Package as zip: `Snap/` folder + `postpro.ipynb` + `requirements.txt`
3. Distribute via course management system (Canvas, Moodle, etc.)
4. Students extract and run locally

**Student requirements:**
- 5+ GB free disk space
- Python 3.8+ with Jupyter
- Basic command line familiarity for pip install

### Option 2: JupyterHub Deployment

**Pros:** Centralized, no local installation needed

**Setup:**
1. Deploy to institutional JupyterHub
2. Pre-install dependencies in server environment
3. Mount shared data volume (single copy of Snap/ folder)
4. Students access via web browser

**Resource requirements:**
- 10 GB storage per concurrent student (or shared read-only data mount)
- 2-4 GB RAM per student session

### Option 3: Cloud Notebooks (Colab, Binder)

**Pros:** Zero local setup, accessible anywhere

**Cons:** Large data transfer on every session startup

**Setup:**
- Upload notebook to GitHub
- Configure Binder or Colab to fetch data from Dropbox
- Provide direct launch link to students

## Class Activity Suggestions

### Activity 1: Identify Coherent Structures (30 min)

**Objective:** Connect visual observations to turbulence theory

**Instructions:**
1. Run notebook to generate u and v contour plots
2. Identify velocity streaks in streamwise velocity
3. Identify ejection/sweep events in wall-normal velocity
4. Measure approximate streak spacing (students measure in wall units)
5. Compare with theoretical predictions from literature

**Discussion prompts:**
- Why are streaks elongated in streamwise direction?
- How do ejection/sweep events transport momentum?
- What Reynolds number effects would you expect?

### Activity 2: Explore Different Visualizations (45 min)

**Objective:** Develop computational exploration skills

**Modifications students implement:**
1. Change z-location from 0.5 to other wall-normal positions (0.1, 0.3, 0.7, 0.9)
2. Add vorticity calculation and visualization
3. Plot mean velocity profile vs. wall-normal distance
4. Experiment with different colormaps and contour levels

**Deliverable:** Students submit modified notebook showing 3+ new visualizations

### Activity 3: Animation Analysis (60 min)

**Objective:** Understand temporal evolution of turbulent structures

**Tasks:**
1. Generate GIF animation from multiple snapshots
2. Track individual velocity streak evolution over time
3. Measure approximate timescales of turbulent events
4. Relate to large-eddy-turnover time concept

**Advanced:** Students calculate autocorrelation of velocity field to quantify decorrelation timescales

## Common Student Questions

**Q: Why does processing take so long?**
A: 87 files × 45 MB each = reading ~4 GB from disk. Optimize by processing subset first, then full dataset.

**Q: What is staggered grid and why adjust?**
A: DNS solvers stagger variables for numerical stability. Adjustment ensures u, v, p are at same spatial location for consistent visualization.

**Q: Can we visualize 3D data?**
A: Current notebook uses 2D slices. Extension: use `mayavi` or `pyvista` for 3D volume rendering (instructor can provide as advanced challenge).

**Q: How do I change the visualization plane?**
A: Modify the slicing index. Currently `z=0.5` extracts mid-height. Change to `z=0.1` for near-wall region, etc.

## Grading Rubric Suggestions

### Basic Completion (60%)
- [ ] Successfully run notebook without errors (20%)
- [ ] Generate u and v contour plots (20%)
- [ ] Create animation GIF (20%)

### Analysis and Interpretation (30%)
- [ ] Identify and label coherent structures (10%)
- [ ] Measure characteristic length scales (10%)
- [ ] Connect observations to turbulence theory (10%)

### Exploration and Modification (10%)
- [ ] Implement at least one notebook modification (5%)
- [ ] Document new visualization and physical interpretation (5%)

## Technical Support Tips

**Common installation issues:**

1. **h5py installation fails:**
   - Solution: `conda install h5py` (use conda if pip fails)

2. **Out of memory errors:**
   - Solution: Process snapshots sequentially, not all at once
   - Reduce number of snapshots loaded simultaneously

3. **Slow performance on Windows:**
   - HDF5 I/O slower on Windows vs. Linux/Mac
   - Consider JupyterHub deployment for Windows-heavy classes

**Data integrity check:**
```python
import h5py
import glob

# Verify all 87 files readable
files = sorted(glob.glob('Snap/snapshot_*.h5'))
print(f"Found {len(files)} files")

for f in files:
    with h5py.File(f, 'r') as hf:
        assert 'u' in hf.keys(), f"Missing 'u' in {f}"
print("All files verified ✓")
```

## Extension Ideas for Advanced Students

1. **Quantitative Statistics**
   - Calculate Reynolds stress components
   - Compute mean velocity profile
   - Plot turbulence intensity distributions

2. **Comparison with Theory**
   - Compare mean profile with log-law
   - Validate buffer layer scaling
   - Check von Kármán constant

3. **Machine Learning Applications**
   - Train simple neural network to predict v from u
   - Cluster analysis of turbulent structures
   - POD (Proper Orthogonal Decomposition) of snapshots

4. **Parameter Studies**
   - Compare with different Re_τ datasets (if available)
   - Analyze roughness effects (if rough wall data provided)

## Course Feedback from ME830 Deployment

**What worked well:**
- Students appreciated hands-on engagement with real research data
- Visual nature made abstract turbulence concepts tangible
- Minimal coding barrier (copy-paste with minor modifications)

**What to improve:**
- Provide clearer guidance on physical interpretation
- Add structured checkpoints to prevent getting lost in code
- Offer troubleshooting guide for installation issues

**Student quotes:**
- "Finally understand what Reynolds decomposition actually means"
- "Seeing velocity streaks form and break down was eye-opening"
- "Never thought I could work with 4 GB of DNS data on my laptop"

## Citation for Educational Use

If you use this tool in your course, please cite:

```
Blomberg, M., & Yuan, J. (2024). Interactive DNS Turbulent Channel Flow
Visualization for Educational Outreach. Michigan State University.
GitHub: [repository URL]
```

And consider sharing your experience:
- Email: [instructor contact]
- Include: course level, enrollment, student feedback, modifications made

## License

This educational material is provided under MIT License. You are free to:
- Use in any educational setting
- Modify for your course needs
- Distribute to students
- Build upon for your own materials

Attribution appreciated but not required.

---

**Questions?** Contact Prof. Junlin Yuan, Michigan State University
