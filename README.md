# 🧭 Mastering Nested Data Traversal in Python

### From File Systems to Abstract Syntax Trees

> **A Comprehensive Guide to Traversing Any Nested Structure in Python — Files, JSON, HTML, or Code.**

---

## 📘 Overview

This repository accompanies the book/guide **“Mastering Nested Data Traversal in Python”**, an in-depth exploration of how to understand, navigate, and transform nested data structures using a consistent, transferable mental model.

Whether you're walking through directories with `os.walk()`, parsing JSON APIs, scraping HTML with BeautifulSoup, or analyzing code via Abstract Syntax Trees — this guide reveals the **universal traversal pattern** underlying them all.

---

## 🧩 Core Idea

Across vastly different domains, the same fundamental questions arise:

1. **Where am I?** (Current position)
2. **What’s here?** (Current data)
3. **Where can I go?** (Children / next nodes)
4. **What am I looking for?** (Goal / termination condition)

This project helps you **internalize this universal traversal pattern** and apply it consistently across:

- File systems (`os`, `pathlib`)
- JSON & nested dictionaries
- HTML / DOM trees (`BeautifulSoup`)
- Abstract Syntax Trees (Tree-sitter)
- Custom hierarchical data

---

## 🧠 What You’ll Learn

- Identify traversal problems across different domains.
- Implement recursive and iterative traversals.
- Build robust, memory-efficient data exploration functions.
- Apply consistent reasoning across `os.walk()`, JSON, HTML, and ASTs.
- Design reusable traversal utilities with error handling and performance in mind.

---

## 📚 Repository Structure

| Directory / File | Description                                                     |
| ---------------- | --------------------------------------------------------------- |
| `01_foundation/` | Universal traversal pattern and decision framework              |
| `02_filesystem/` | File and directory traversal using `os.walk()` and custom logic |
| `03_json/`       | Traversing and transforming nested JSON data                    |
| `04_html/`       | Navigating HTML trees with BeautifulSoup                        |
| `05_ast/`        | Code traversal using Tree-sitter (ASTs)                         |
| `06_advanced/`   | Optimization, error handling, and reusable patterns             |
| `07_cases/`      | Real-world case studies and applied examples                    |
| `appendices/`    | Reference patterns, cheat sheets, and solutions                 |
| `00_TOC.md`      | Table of Contents (you’re here)                                 |
| `LICENSE`        | MIT License text                                                |
| `README.md`      | This file                                                       |

---

## 🧪 Example Topics

### ✅ File System Traversal

- Building a directory visualizer.
- Skipping directories dynamically.
- Implementing safe recursion and early stopping.

### ✅ JSON and Nested Dicts

- Recursive JSON search for keys and values.
- Flattening and restructuring data.
- Using `jsonpath-ng` and `pandas.json_normalize()` effectively.

### ✅ HTML Trees

- Contextual scraping with BeautifulSoup.
- Navigating irregular HTML safely.
- Extracting structured data from messy sources.

### ✅ AST Traversal (Tree-sitter)

- Understanding syntax trees for Python and beyond.
- Building tools to extract functions, imports, and complexity metrics.
- Designing efficient, reusable AST search utilities.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Intermediate Python knowledge (functions, classes, recursion)
- Basic familiarity with `os.walk()` and dictionaries

### Installation

```bash
git clone https://github.com/yourusername/mastering-nested-data-traversal.git
cd mastering-nested-data-traversal
pip install -r requirements.txt
```

### Running Examples

Each section includes example scripts:

```bash
python 02_filesystem/oswalk_examples.py
python 03_json/json_search.py
```

---

## 🧩 Related Tools

- `os`, `pathlib`
- `BeautifulSoup4`
- `Tree-sitter`
- `jsonpath-ng`
- `pandas.json_normalize()`

---

## 🏗️ Contributing

Contributions, corrections, and extensions are welcome!
If you find an error or want to add a new traversal example, please open a pull request or issue.

---

## 🧾 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 💡 Author Notes

**Intended Audience:**
Python developers seeking to deepen their understanding of traversal logic across diverse data domains.

**Reading Paths:**

- 🏃 **Quick Learner:** Chapters 1–3, 11–13, 22–23
- 🧭 **Comprehensive:** Read sequentially
- 🔍 **Reference:** Jump to Chapter 23 for the toolkit

---

## 🔗 Further Reading

- Python Official Documentation (`os`, `json`, `ast`)
- Tree-sitter Documentation
- BeautifulSoup4 Reference
- _Fluent Python_ by Luciano Ramalho
- _Structure and Interpretation of Computer Programs_ (SICP)

---

## 🧭 Summary

> **Traversing is understanding.**
>
> From directories to dictionaries, HTML to ASTs — once you see the universal traversal pattern, you can navigate any nested structure with confidence.

---

© 2025 [Your Name]. Released under the MIT License.
