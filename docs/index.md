---
title: Home
nav_order: 0
---

# Teacher-Guided Spatio-Temporal Autoencoder Learning for Unlabeled Video

## Project Overview

This ECE 551 Part 2 project investigates whether a configurable spatio-temporal autoencoder can acquire semantic knowledge from frozen CLIP vision representations while retaining spatial and temporal information useful for activity recognition and Video Question Answering (VideoQA).

The frozen CLIP vision encoder serves as the semantic teacher. A compact autoencoder combines reconstruction with semantic distillation into a separate CLIP-compatible head. CLIP embeddings are supervisory targets rather than independent ground truth.

## Research Question

Can a spatio-temporal autoencoder acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining video information useful for activity recognition and VideoQA?

## Workflow

<a href="images/overview/overview_pipeline.png" target="_blank">
  <img src="images/overview/overview_pipeline.png" width="1000" alt="ECE 551 Part 2 overview showing NExT-QA inputs, notebook dependencies, and execution paths">
</a>

See [Notebooks](Notebooks.md) for responsibilities, dependencies, and individual notebook descriptions.

## Documentation

- [Experiments](Experiments.md)
- [Notebooks](Notebooks.md)
- [Results and Insights](Results_and_Insights.md)
- [Experiment Roadmap](Experiment_Roadmap.md)
- [Project Directory Structure](Project_Directory_Structure.md)
- [Frequently Asked Questions](FAQs.md)

## Author

**Phil Gailinas**

- M.S. Computer Engineering candidate
- University of New Mexico
- Part 2 initiated in September 2026

## License

This project is intended for academic and research use.
