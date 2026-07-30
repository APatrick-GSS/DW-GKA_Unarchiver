# DW GKA Unarchiver

Command-line utility to extract and inspect .gka files produced by DW devices. Intended to help recover individual epochs, metadata, and embedded CSV-like records.

## Usage
- Run the script with a .gka file path. It will extract contained files to a subfolder and print a summary of contained epochs.
- Supports batch extraction of directories of .gka files.

## How it works (high level)
.gka files are compressed archives with proprietary structure. The tool:
1. Detects archive container format (zip-like) and extracts raw entries.
2. Parses known record headers to split epoch blocks and metadata.
3. Converts binary timestamp and value blocks into human-readable CSV rows.

## Dependencies
- Python 3.8+
- Standard library only (zipfile, struct, datetime)

## Notes
This is a best-effort tool for inspection and recovery; some proprietary variations may not be fully supported.