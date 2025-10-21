#!/usr/bin/env python3
"""
Verify DNS turbulence dataset integrity
Run this after downloading data to ensure all files are present and readable
"""

import h5py
import glob
from pathlib import Path

def verify_dataset():
    """Verify that all 87 HDF5 snapshots are present and readable"""

    print("DNS Turbulence Dataset Verification")
    print("=" * 50)

    # Check if Snap directory exists
    snap_dir = Path('Snap')
    if not snap_dir.exists():
        print("❌ ERROR: Snap/ directory not found!")
        print("   Please download data from Dropbox and extract here.")
        return False

    print(f"✓ Found Snap/ directory")

    # Find all snapshot files
    snapshot_files = sorted(snap_dir.glob('snapshot_*.h5'))
    num_files = len(snapshot_files)

    print(f"✓ Found {num_files} snapshot files")

    if num_files != 87:
        print(f"⚠️  WARNING: Expected 87 files, found {num_files}")
        missing = []
        for i in range(1, 88):
            expected = snap_dir / f"snapshot_{i:04d}.h5"
            if not expected.exists():
                missing.append(i)
        if missing:
            print(f"   Missing snapshots: {missing[:10]}" +
                  (" ..." if len(missing) > 10 else ""))
        return False

    # Verify each file is readable and contains expected data
    print("\nVerifying file integrity...")
    required_keys = ['ux', 'uy', 'uz', 'p', 'x', 'y', 'z']
    errors = []

    for i, filepath in enumerate(snapshot_files, 1):
        try:
            with h5py.File(filepath, 'r') as f:
                # Check for required datasets
                missing_keys = [key for key in required_keys if key not in f.keys()]
                if missing_keys:
                    errors.append(f"{filepath.name}: missing {missing_keys}")
                    continue

                # Verify shapes are consistent
                ux_shape = f['ux'].shape
                if len(ux_shape) != 3:
                    errors.append(f"{filepath.name}: unexpected ux shape {ux_shape}")

            if i % 10 == 0:
                print(f"  Checked {i}/87 files...", end='\r')

        except Exception as e:
            errors.append(f"{filepath.name}: {str(e)}")

    print(f"  Checked {num_files}/87 files... Done!")

    if errors:
        print(f"\n❌ Found {len(errors)} errors:")
        for error in errors[:5]:
            print(f"   - {error}")
        if len(errors) > 5:
            print(f"   ... and {len(errors)-5} more")
        return False

    # Calculate total size
    total_size = sum(f.stat().st_size for f in snapshot_files)
    size_gb = total_size / (1024**3)

    print(f"\n✓ All files verified successfully!")
    print(f"  Total dataset size: {size_gb:.2f} GB")
    print(f"  Average file size: {total_size/num_files/1024/1024:.1f} MB")

    # Print sample data info
    print("\nSample data structure (from first snapshot):")
    with h5py.File(snapshot_files[0], 'r') as f:
        print(f"  Grid dimensions: {f['ux'].shape}")
        print(f"  Available fields: {list(f.keys())}")

    print("\n" + "=" * 50)
    print("✅ Dataset ready for use!")
    print("   Run: jupyter notebook postpro.ipynb")

    return True

if __name__ == "__main__":
    import sys
    success = verify_dataset()
    sys.exit(0 if success else 1)
