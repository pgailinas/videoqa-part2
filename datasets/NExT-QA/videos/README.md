# NExT-QA video cache

Video files are not included in the repository. Notebook 22 restores the expected 5,440 MP4 files during dataset preparation: it reuses a complete local cache, otherwise copies the configured Part 2 Drive release archive when available, or downloads the configured public archive.

Extracted videos belong under this directory. `.gitignore` excludes the directory contents except for this README.
