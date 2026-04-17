# Synthetic Instruction Generation Framework

A modular and scalable framework for generating high-quality synthetic instruction datasets for training and evaluating large language models (LLMs).

This repository implements **three complementary pipelines**, each targeting a different aspect of data generation:

* **Evolv-Instruct Pipeline** — progressively increases instruction complexity
* **Erroneous Prompt Pipeline** — generates flawed prompts for robustness training
* **Magpie Pipeline** — generates high-quality instructions from scratch using controlled sampling

---


#  Project Structure

```
src/
│
├── core/
│   ├── llm.py
│   ├── mutation_evolv.py
│   ├── validation_evolv.py
│   ├── metadata_evolv.py
│   ├── pipeline_evolv.py
│   ├── magpie_pipeline.py
│
├── configs/
│   ├── math_evolv.py
│   ├── reasoning_evolv.py
│   ├── code_evolv.py
│   ├── nl_evolv.py
│   ├── magpie_domain.py
│
├── evolv.py
├── erroneous.py
├── magpie.py
│
error_taxonomy.py
```

---

#  Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <repo-name>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

#  Pipeline 1: Evolv-Instruct

## Overview

Expands seed instructions into a larger dataset by iteratively applying transformations that increase complexity, diversity, and reasoning depth.

---

## How It Works

### Step 1: Load Seed Instructions

* Input from CSV or Parquet
* Supports single-domain or mixed-domain data

### Step 2: Mutation

Applies 1–2 transformations:

* Add constraints
* Deepen reasoning
* Concretize inputs
* Increase reasoning complexity
* Introduce edge cases
* Expand task breadth

### Step 3: Validation

* Filters low-quality outputs
* Ensures domain consistency

### Step 4: Metadata Generation

Adds:

* Expected difficulty change
* Transformation note

### Step 5: Iterative Expansion

* Repeated over multiple rounds (default: 4)
* Produces progressively complex instructions

---

## Input Format

| column      | description                     |
| ----------- | ------------------------------- |
| instruction | seed instruction (required)     |
| domain      | required for mixed domain input |

---

## Usage

```bash
python src/evolv.py   --domain code   --input_file data/test_math.parquet   --output_file data/output_evolv.parquet   --rounds 4   --max_workers 8
```

---

## Output Schema

| column                     | description            |
| -------------------------- | ---------------------- |
| original_prompt            | original instruction   |
| instruction                | evolved instruction    |
| domain                     | domain type            |
| type                       | mutation applied       |
| level                      | evolution depth        |
| expected difficulty change | difficulty descriptor  |
| note                       | transformation summary |

---

# ⚠️ Pipeline 2: Erroneous Prompt Generation

## Overview

Generates realistic erroneous prompts to train and evaluate model robustness, error detection, and correction capabilities.

---

## How It Works

### Step 1: Error Taxonomy Expansion

* Loads predefined error categories (`error_taxonomy.py`)
* Expands into (domain, error, variation) tasks

### Step 2: Prompt Generation

* Generates erroneous prompts using LLM
* Ensures diversity across context, structure, and values

### Step 3: Difficulty Assignment

* Samples difficulty level (1–4)

### Step 4: Validation

Each sample is checked for:

* Correct error category
* Valid corrected prompt
* Realistic phrasing
* Proper difficulty format

### Step 5: Deduplication

* Removes duplicate or near-duplicate prompts

---

## Usage

```bash
python src/erroneous.py   --output_file data/output_erroneous.parquet   --domain math   --samples_per_error 50   --max_workers 50   --retries 3
```

* If `--domain` is not provided → all domains are used

---

## Output Schema

| column                   | description                   |
| ------------------------ | ----------------------------- |
| Domain                   | domain type                   |
| Erroneous Prompt         | flawed input                  |
| Error Category           | type of error                 |
| Error Description        | explanation of error          |
| Expected Model Behaviour | expected correction behaviour |
| Corrected Prompt         | fixed version                 |
| Difficulty to Detect     | difficulty (1–4)              |
| Evaluator Notes          | additional notes              |

---

#  Pipeline 3: Magpie Synthetic Generation

## Overview

Generates high-quality instructions from scratch using structured task sampling and LLM-based filtering.

This pipeline is designed for creating **clean, diverse, instruction-only datasets**.

---

## How It Works

### Step 1: Task Construction

* Tasks are created using:

  * Domain
  * Subdomain
  * Difficulty level (0–4)
* Sampling is balanced across subdomains

### Step 2: Instruction Generation

* LLM generates instructions with constraints:

  * Domain and subdomain alignment
  * Controlled difficulty
  * ≤ 40 words
  * No explanation

### Step 3: Response Generation (Internal)

* A response is generated for evaluation
* Not included in final dataset

### Step 4: Quality Filtering

* LLM-based judge evaluates:

  * Correctness
  * Completeness
  * Relevance
* Only valid samples are retained

### Step 5: Deduplication

* Removes duplicate instructions

### Step 6: Final Output

* Clean instruction dataset

---

## Usage

```bash
python -m src.magpie   --domain math   --samples_per_subdomain 50   --max_workers 10   --output data/output.parquet
```

---

## Output Schema

| column      | description           |
| ----------- | --------------------- |
| Domain      | domain type           |
| Subdomain   | subdomain category    |
| Instruction | generated instruction |
| Difficulty  | difficulty level      |

---

#  Extending the Framework

To add a new domain:

1. Add validation logic in `validation_evolv.py`
2. Add mutation prompts in `mutation_evolv.py`
3. Update metadata logic (optional)
4. Create config in `configs/`
5. Register in CLI (`evolv.py`)

* Add domain/subdomain in `error_taxonomy.py` (for erroneous pipeline)
* Add subdomain/domain in `magpie_domain.py` (for magpie pipeline)

---

#  Requirements

* Python 3.9+
* API access (configure in `llm.py`)
* Input must follow required schema

---
