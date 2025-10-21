# Contributing to DNS Turbulence Visualization

Thank you for your interest in improving this educational tool! Contributions are welcome from educators, students, and researchers.

## How to Contribute

### Reporting Issues

**Found a bug or have a suggestion?**

Open an issue on GitHub with:
- Clear description of the problem or suggestion
- Steps to reproduce (for bugs)
- Your environment (OS, Python version, package versions)
- Screenshots if applicable

**Examples of helpful issues:**
- "Notebook fails on Windows 11 with h5py error..."
- "Suggestion: Add vorticity visualization"
- "Typo in README section 3.2"

### Contributing Code

**We welcome contributions for:**
- Bug fixes
- New visualization features
- Performance improvements
- Documentation improvements
- Additional educational materials

**Contribution workflow:**

1. **Fork the repository**
   ```bash
   # Click "Fork" on GitHub, then:
   git clone https://github.com/YOUR_USERNAME/dns-turbulence-viz.git
   cd dns-turbulence-viz
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow existing code style
   - Add comments for clarity
   - Test with the actual dataset

4. **Commit with clear messages**
   ```bash
   git commit -m "Add vorticity visualization to notebook"
   ```

5. **Push and create Pull Request**
   ```bash
   git push origin feature/your-feature-name
   # Then create PR on GitHub
   ```

## Code Standards

### Python Style

- Follow PEP 8 guidelines
- Use descriptive variable names (avoid single letters except i, j, k for loops)
- Add docstrings to functions
- Keep notebook cells focused (one concept per cell)

**Good example:**
```python
def extract_2d_slice(velocity_field, z_index):
    """
    Extract 2D slice from 3D velocity field at specified z-location

    Args:
        velocity_field: 3D numpy array (nx, ny, nz)
        z_index: Integer index for wall-normal location

    Returns:
        2D numpy array (nx, ny)
    """
    return velocity_field[:, :, z_index]
```

**Avoid:**
```python
def f(v, z):  # Unclear names, no docstring
    return v[:,:,z]
```

### Notebook Guidelines

**For educational clarity:**
- Add markdown cells explaining each step
- Include physical interpretation, not just code
- Use clear section headings
- Show sample output (don't hide visualizations)
- Keep total runtime under 5 minutes on typical laptop

**Cell organization:**
1. Import statements (first cell)
2. Configuration parameters (second cell)
3. Data loading functions
4. Processing functions
5. Visualization functions
6. Main execution workflow

### Documentation Standards

- Use clear, accessible language (target: undergraduate level)
- Define technical terms on first use
- Include examples and sample outputs
- Add links to relevant references

## Types of Contributions Needed

### High Priority

- [ ] Add automated testing (verify notebook runs end-to-end)
- [ ] Create Docker container for zero-setup deployment
- [ ] Add progress bars for long-running operations
- [ ] Implement widget-based GUI for non-coders
- [ ] Add vorticity and Q-criterion visualizations

### Medium Priority

- [ ] Calculate and visualize turbulence statistics
- [ ] Add comparison with log-law and theory
- [ ] Create 3D visualization option (mayavi/pyvista)
- [ ] Implement POD analysis capability
- [ ] Add Reynolds stress calculation

### Documentation

- [ ] Video tutorial for setup and basic use
- [ ] Case studies from different courses
- [ ] Troubleshooting guide expansion
- [ ] Translation to other languages

### Dataset Extensions

If you have DNS data you'd like to contribute:
- Different Reynolds numbers (Re_τ = 395, 590, etc.)
- Different geometries (pipe flow, boundary layer)
- Rough wall cases
- Compressible flow data

Contact maintainers before preparing large datasets.

## Testing Guidelines

**Before submitting PR, verify:**

1. **Notebook runs completely**
   ```bash
   jupyter nbconvert --to notebook --execute postpro.ipynb
   ```

2. **No new dependencies** (or update requirements.txt)

3. **Output files reasonable size**
   - Generated images < 5 MB each
   - Animations < 20 MB

4. **Cross-platform compatibility**
   - Test on Windows/Mac/Linux if possible
   - Use `pathlib.Path()` for file paths (not string concatenation)

5. **Documentation updated**
   - README reflects new features
   - Add to INSTRUCTOR_GUIDE if relevant for teaching

## Review Process

**What to expect:**

1. **Automated checks** (if CI/CD configured)
   - Code style verification
   - Notebook execution test
   - Link validity check

2. **Maintainer review** (typically within 1 week)
   - Code quality and clarity
   - Educational value
   - Performance impact
   - Documentation completeness

3. **Feedback and iteration**
   - Address reviewer comments
   - Update PR with changes
   - Re-request review

4. **Merge and release**
   - Accepted PRs merged to main branch
   - Contributor credited in README
   - Significant features announced in releases

## Code of Conduct

### Our Standards

**We are committed to:**
- Welcoming and inclusive environment
- Respectful, constructive feedback
- Focus on educational impact
- Recognition of all contributors

**Not acceptable:**
- Harassment or discrimination
- Unconstructive criticism
- Off-topic discussions
- Spam or self-promotion

### Enforcement

Violations reported to maintainers will be reviewed promptly and may result in warning, temporary ban, or permanent ban depending on severity.

## Recognition

**Contributors will be:**
- Listed in README contributors section
- Credited in release notes for significant contributions
- Acknowledged in academic papers using this tool (if substantial contribution)

**Contribution types recognized:**
- Code contributions
- Documentation improvements
- Bug reports and testing
- Educational materials and case studies
- Community support (answering questions)

## Questions?

**Need help contributing?**

- Open a "Question" issue on GitHub
- Email maintainers: [contact email]
- Join discussions in GitHub Discussions (if enabled)

**First time contributing to open source?**

Great! This is a welcoming project for first-timers. Look for issues tagged:
- `good first issue` - Easy tasks to get started
- `documentation` - Writing-focused contributions
- `help wanted` - Areas where we need assistance

---

Thank you for helping make turbulence education more accessible! 🌊
