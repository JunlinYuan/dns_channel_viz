# DNS Turbulent Channel Flow Visualization

Interactive Jupyter notebook for visualizing Direct Numerical Simulation (DNS) data of turbulent channel flow. Developed for educational outreach at Michigan State University.

## Overview

This project provides an accessible tool for processing and visualizing research-quality DNS data of turbulent channel flow at Re_τ = 180. The interactive Jupyter notebook allows students with minimal coding background to explore complex turbulence phenomena through hands-on visualization.

**Key Features:**
- Process HDF5 snapshots of DNS turbulence data (5 samples included, full 87-snapshot dataset available via Dropbox)
- Generate contour plots of velocity fields (streamwise and wall-normal components)
- Create GIF animations showing temporal evolution of turbulent structures
- Identify coherent structures like velocity streaks and vortical motions

**Educational Context:**
- Developed by undergraduate student Madeline Blomberg (Michigan State University)
- Deployed in ME830 graduate-level fluid mechanics course (Fall 2024)
- Demonstrates that research-quality computational tools can be made accessible through appropriate infrastructure

## Quick Start

### Prerequisites

- Python 3.8+
- Jupyter Notebook or JupyterLab
- ~300 MB free disk space (sample data), or 5+ GB for full dataset

### Installation

1. Clone this repository:
```bash
git clone https://github.com/[YOUR_USERNAME]/dns_channel_viz.git
cd dns_channel_viz
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. **Quick Start with Sample Data (Included)**:
   - The repository includes 5 sample snapshots in the `Snap/` folder (~225 MB)
   - These samples demonstrate the visualization workflow
   - Simply launch Jupyter and run the notebook (see step 4 below)

4. **Optional: Download Full Dataset**:
   - **Full dataset Dropbox link**: https://www.dropbox.com/scl/fo/3ka6l5uun14aftz775377/AFe3RRezIX1lcLTeDheJiTE?rlkey=dq15zmog8isxlw3txiw64xftl&dl=0
   - Download all 87 HDF5 files (~3.8 GB total)
   - Replace the `Snap/` folder in the repository with the downloaded full dataset
   - The code will automatically process all available snapshots in the `Snap/` folder
   - **No code changes needed** - the notebook automatically detects and processes all `.h5` files in the `Snap/` directory

5. Launch Jupyter:
```bash
jupyter notebook postpro.ipynb
```

## Dataset Specifications

**Flow Configuration:**
- Turbulent channel flow at friction Reynolds number Re_τ = 180
- **Sample dataset (included)**: 5 snapshots (~225 MB)
- **Complete dataset (Dropbox)**: 87 HDF5 files (~3.8 GB)
- Each snapshot: 45 MB, contains 3D velocity fields (u, v, p) and grid coordinates (x, y, z)
- Temporal coverage: ~1 large-eddy-turnover time

**Visualization:**
- 2D slices extracted in x-y plane at mid-z location (z=0.5)
- Velocity components normalized by friction velocity (u/u_τ, v/u_τ)
- Reveals velocity streaks, ejection/sweep events fundamental to wall-bounded turbulence

## Usage

The notebook workflow:
1. **Read HDF5 snapshots** from `Snap/` directory
2. **Process staggered grid** data to collocated grid
3. **Extract 2D slices** in x-y plane
4. **Generate contour plots** for u and v velocity components
5. **Create GIF animations** showing temporal evolution

Students can modify:
- Visualization plane (currently z=0.5, can change to any wall-normal location)
- Flow quantities (currently u and v, can add vorticity, Q-criterion, etc.)
- Contour parameters (colormap, number of levels, range)

## Educational Impact

This tool bridges theoretical fluid mechanics concepts with hands-on computational experience:

**Before using this tool (lectures):**
- Learn about staggered grids in DNS
- Reynolds decomposition (mean + fluctuating components)
- Coherent structures in turbulence

**After using this tool (hands-on):**
- Directly observe velocity streaks and vortical motions
- See mean-fluctuation decomposition in action
- Explore different cross-sections and flow features
- Develop intuition about turbulent flow physics

## Technical Details

**Computational Requirements:**
- Development: MSU Data Machine (HPCC OnDemand Jupyter interface)
- Deployment: Student personal laptops (workflow packaged as zip file)
- Processing: 4 GB dataset handled efficiently through h5py chunked reading

**Python Libraries:**
- `h5py`: HDF5 file I/O
- `numpy`: Numerical array operations
- `matplotlib`: Visualization and contour plots
- `PIL`: Animation generation (GIF creation)

## Sample Visualization

![Turbulent Channel Flow](screenshot.png)

**Upper panel:** Streamwise velocity (u/u_τ) showing elongated high/low-speed streaks characteristic of wall-bounded turbulence

**Lower panel:** Wall-normal velocity (v/u_τ) showing alternating upward/downward motion (ejection/sweep events)

## Future Extensions

Potential enhancements for expanded educational impact:
- Additional flow statistics (mean profiles, Reynolds stresses)
- Interactive vorticity and Q-criterion visualizations
- Widget-based GUI for non-coding users (K-12 outreach)
- Containerized environment (Docker) for simplified deployment
- API-based remote HPCC access (eliminate local data storage requirements)

## Citation

If you use this tool in educational or research contexts:

```
Blomberg, M., & Yuan, J. (2024). Interactive DNS Turbulent Channel Flow Visualization
for Educational Outreach. Michigan State University.
https://github.com/[YOUR_USERNAME]/dns_channel_viz
```

## Acknowledgments

**Project Team:**
- **Madeline Blomberg** (Michigan State University) - Undergraduate developer
- **Prof. Junlin Yuan** (Michigan State University) - Faculty advisor

**Support:**
- MSU Data Machine infrastructure (ICER)
<!-- - Craig Gross (ICER) - Technical assistance -->
- ME830 graduate fluid mechanics course (Fall 2024)

<!-- **Funding:**
- NSF CC* Compute Grant: MSU Data Machine -->

## License

MIT License - See [LICENSE](LICENSE) for details

## Contact

**Questions or feedback?**
- Prof. Junlin Yuan: [email]
- Department of Mechanical Engineering, Michigan State University
- Turbulent Simulation and Modeling Lab

---

**Keywords:** DNS, turbulence, channel flow, visualization, education, CFD, computational fluid dynamics, Jupyter notebook
