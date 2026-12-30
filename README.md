# MMIF Inspector

The inspector runs on a summary of a MMIF file created by the `mmif summarize` CLI command and it generates a mini website from the summary. See [docs/input-example.md](docs/input-example.md) for an example input file.

This code requries Python 3.10 or higher and the Jinja module:

```bash
$ pip install jinja2==3.1.*
```

An installable package is available on [PyPI](https://pypi.org/project/mmif-inspector/).

## Try the sample summaries

Both inputs use synthetic data and require no media files. From the repository
root with the package installed, render each one into a separate, new directory.
The inspector removes existing HTML files in the output directory.

```bash
inspect -i docs/examples/views-only.json -o demo-views
inspect -i docs/examples/station.json -o demo-station
```

- [Views only](docs/examples/views-only.json) shows how a view with a warning
  appears when the summary has no transcript, captions or timeframes.
- [Station](docs/examples/station.json) covers a twelve-second clip. Open
  `demo-station/index.html` to see both documents and the platform segment
  covering half the clip. Follow the links to compare the timeframes, captions,
  transcript and the place name extracted from the transcript.

## Usage

The inspector is implemented as a Python package and comes with the `inspect` command utility. If you have installed the package you can use:

```bash
$ inspect -i SUMMARY_FILE -o DIRECTORY
```

If not installed, you can also use the  `run_inspector.py` script:

```bash
$ cd code
$ python run_inspector.py -i SUMMARY_FILE -o OUTPUT_DIR
```

Usage within Python code:

```python
>>> from inspector.inspect import create_www
>>> create_www('path_to_summary_file', 'output_directory')
```
