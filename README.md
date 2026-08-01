<div align="center">
  <img src="docs/banner.svg" alt="Multimodal Data-to-Text — natural-language image captioning with Vertex AI" width="100%">
</div>
# Multimodal Data-to-Text Generation — GCP Vertex AI

A pipeline that uses **Google Vertex AI ImageText** (`imagetext@001`) to generate natural-language captions for large image datasets, then filters and analyses those captions to produce binary classification labels. Built for appliance image classification at scale on Google Cloud Platform.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://python.org)
[![GCP Vertex AI](https://img.shields.io/badge/GCP-Vertex%20AI-4285F4)](https://cloud.google.com/vertex-ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## Pipeline

```mermaid
graph LR
    A[Image Dataset\nper-category dirs] --> B[visual_caption.py\nVertex AI imagetext@001]
    B --> C[Caption cache\nper-image .txt files]
    C --> D[caption_based_filter.py\nKeyword match]
    C --> E[captions_filter.py\nNLTK lemmatization]
    D --> F[Labelled CSV\nimage_path, caption, label]
    E --> F
    F --> G[analyze_false_positives.py\nError analysis]
    F --> H[analyze_filtering.py\nFilter statistics]
```

### Key Design Decisions

- **Caption caching** — Vertex AI calls are expensive; each image's captions are written to a `.txt` file so re-runs skip already-processed images.
- **Two filter strategies** — simple keyword match (`caption_based_filter.py`) vs. NLTK lemmatization (`captions_filter.py`) for robustness to morphological variants.
- **False-positive analysis** — dedicated scripts measure filter precision and surface systematic errors.

---

## Scripts

| Script | Purpose |
|---|---|
| `visual_caption.py` | Batch-generate captions for all images; write labelled output file |
| `visual_caption_list.py` | Variant: outputs a list format instead of flat file |
| `caption_based_filter.py` | Filter captions by appliance keyword (simple match) |
| `captions_filter.py` | Filter with NLTK lemmatization (handles plurals/conjugations) |
| `analyze_false_positives.py` | Analyse false-positive rate of caption filter |
| `analyze_filtering.py` | Summary statistics of filter performance |

---

## Quick Start

### 1. Install dependencies

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m nltk.downloader wordnet averaged_perceptron_tagger
```

### 2. Authenticate with GCP

```bash
gcloud auth application-default login
```

### 3. Configure environment

```bash
export GCP_PROJECT_ID=your-gcp-project-id
export GCP_LOCATION=us-central1
export IMAGE_DIR=data/images/          # structured as data/images/<category>/*.jpg
export CAPTION_DIR=data/captions/      # caption cache written here
export OUTPUT_FILE=results/image_caption_label.txt
```

### 4. Generate captions

```bash
python visual_caption.py
# Calls Vertex AI imagetext@001 for each uncached image
# Outputs: results/image_caption_label.txt  (path, caption, label per line)
```

### 5. Filter and analyse

```bash
python caption_based_filter.py    # keyword filter
python captions_filter.py         # lemmatized filter
python analyze_false_positives.py # error analysis
python analyze_filtering.py       # filter statistics
```

---

## Input Data Format

```
data/images/
├── thermostat/
│   ├── img_001.jpg
│   └── img_002.jpg
├── refrigerator/
│   └── ...
└── ...
```

The **category directory name** is used as the appliance label for matching against generated captions.

## Output Format

`results/image_caption_label.txt` — one record per line, comma-separated:
```
/path/to/image.jpg,a white thermostat mounted on a wall,1
/path/to/image.jpg,a stainless steel kitchen appliance,0
```

> **Data not included** — images and generated caption files are not committed. Run `visual_caption.py` against your own GCP project and image dataset.

---

## Requirements

- Google Cloud project with **Vertex AI API** enabled
- `imagetext@001` model access (available in `us-central1`)
- GCP Application Default Credentials configured

---

## License

MIT © 2026 Ashish Gupta
