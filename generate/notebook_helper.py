"""
notebook_helper.py — Utility for programmatically creating Jupyter notebooks.

Usage:
    from notebook_helper import NotebookBuilder

    nb = NotebookBuilder()
    nb.md("# Title\\n\\nSome markdown content")
    nb.code("import pandas as pd\\ndf = pd.read_csv('data.csv')")
    nb.save("output.ipynb")
"""

import json
import hashlib
import time


class NotebookBuilder:
    """Builds a Jupyter notebook (.ipynb) programmatically."""

    def __init__(self):
        self.cells = []
        self._counter = 0

    def _make_id(self):
        """Generate a unique cell ID."""
        self._counter += 1
        raw = f"cell-{self._counter}-{time.time()}"
        return hashlib.md5(raw.encode()).hexdigest()[:8]

    @staticmethod
    def _split_source(text):
        """Split text into notebook source format (list of lines with \\n)."""
        if not text:
            return [""]
        lines = text.split('\n')
        if len(lines) == 1:
            return [lines[0]]
        return [line + '\n' for line in lines[:-1]] + [lines[-1]]

    def md(self, source):
        """Add a markdown cell.

        Args:
            source: Markdown text content (can be multi-line string).
        Returns:
            self (for method chaining).
        """
        self.cells.append({
            "cell_type": "markdown",
            "id": self._make_id(),
            "metadata": {},
            "source": self._split_source(source)
        })
        return self

    def code(self, source):
        """Add a code cell.

        Args:
            source: Python code content (can be multi-line string).
        Returns:
            self (for method chaining).
        """
        self.cells.append({
            "cell_type": "code",
            "id": self._make_id(),
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": self._split_source(source)
        })
        return self

    def raw(self, source):
        """Add a raw cell.

        Args:
            source: Raw text content.
        Returns:
            self (for method chaining).
        """
        self.cells.append({
            "cell_type": "raw",
            "id": self._make_id(),
            "metadata": {},
            "source": self._split_source(source)
        })
        return self

    def separator(self, title=""):
        """Add a visual separator (horizontal rule in markdown).

        Args:
            title: Optional section title.
        Returns:
            self (for method chaining).
        """
        if title:
            self.md(f"---\n\n{title}\n\n---")
        else:
            self.md("---")
        return self

    def tier_header(self, tier_num, title):
        """Add a tier header with consistent formatting.

        Args:
            tier_num: Tier number (1-5).
            title: Tier title.
        Returns:
            self (for method chaining).
        """
        icons = {
            1: "📖",
            2: "💻",
            3: "🧪",
            4: "🏋️",
            5: "📝"
        }
        tier_names = {
            1: "LÝ THUYẾT CỐT LÕI",
            2: "CODE MINH HỌA",
            3: "THÍ NGHIỆM TƯƠNG TÁC",
            4: "BÀI TẬP THỰC CHIẾN",
            5: "FLASHCARD & TỰ ĐÁNH GIÁ"
        }
        icon = icons.get(tier_num, "📌")
        name = tier_names.get(tier_num, "")
        self.md(
            f"---\n\n"
            f"# {icon} TẦNG {tier_num}: {name}\n\n"
            f"## {title}\n\n"
            f"---"
        )
        return self

    def experiment(self, name, task_desc, code_template, hint, solution, assert_code=None):
        """Add a complete interactive experiment (Tier 3 pattern).

        Args:
            name: Experiment name.
            task_desc: Task description in Vietnamese.
            code_template: Code with blanks (use ___ for blanks).
            hint: Hint text (shown in collapsed details).
            solution: Solution code.
            assert_code: Optional assertion code to verify the solution.
        Returns:
            self (for method chaining).
        """
        self.md(f"### 🧪 {name}\n\n**Nhiệm vụ:** {task_desc}")
        self.code(code_template)
        if assert_code:
            self.code(assert_code)
        self.md(
            f"<details>\n"
            f"<summary>💡 Gợi ý</summary>\n\n"
            f"{hint}\n\n"
            f"</details>\n\n"
            f"<details>\n"
            f"<summary>✅ Đáp án</summary>\n\n"
            f"```python\n{solution}\n```\n\n"
            f"</details>"
        )
        return self

    def exercise(self, number, name, difficulty, dataset, requirements, rubric):
        """Add a practical exercise (Tier 4 pattern).

        Args:
            number: Exercise number.
            name: Exercise name.
            difficulty: Number of stars (1-3).
            dataset: Dataset description.
            requirements: List of requirement strings.
            rubric: List of rubric items (string).
        Returns:
            self (for method chaining).
        """
        stars = "⭐" * difficulty
        diff_label = {1: "Dễ", 2: "Trung bình", 3: "Khó"}.get(difficulty, "")
        req_text = "\n".join(f"{i+1}. {r}" for i, r in enumerate(requirements))
        rubric_text = "\n".join(f"- [ ] {r}" for r in rubric)

        self.md(
            f"### 🏋️ Bài tập {number}: {name} {stars} ({diff_label})\n\n"
            f"**Dataset:** {dataset}\n\n"
            f"**Yêu cầu:**\n{req_text}\n\n"
            f"**Rubric tự chấm:**\n{rubric_text}"
        )
        self.code(f"# 🏋️ Bài tập {number}: {name}\n# Viết code của bạn ở đây\n")
        return self

    def flashcard(self, number, question, answer):
        """Add a flashcard (Tier 5 pattern).

        Args:
            number: Question number.
            question: Question text.
            answer: Answer text.
        Returns:
            self (for method chaining).
        """
        self.md(
            f"**Câu {number}:** {question}\n\n"
            f"<details>\n"
            f"<summary>🔍 Xem đáp án</summary>\n\n"
            f"{answer}\n\n"
            f"</details>"
        )
        return self

    def checklist(self, title, items):
        """Add a checklist (for Tier 5 self-assessment).

        Args:
            title: Checklist title.
            items: List of checklist items.
        Returns:
            self (for method chaining).
        """
        items_text = "\n".join(f"- [ ] {item}" for item in items)
        self.md(f"### ✅ {title}\n\n{items_text}")
        return self

    def save(self, filepath):
        """Save the notebook to a .ipynb file.

        Args:
            filepath: Output file path.
        """
        notebook = {
            "cells": self.cells,
            "metadata": {
                "kernelspec": {
                    "display_name": "Python 3 (ipykernel)",
                    "language": "python",
                    "name": "python3"
                },
                "language_info": {
                    "codemirror_mode": {
                        "name": "ipython",
                        "version": 3
                    },
                    "file_extension": ".py",
                    "mimetype": "text/x-python",
                    "name": "python",
                    "nbconvert_exporter": "python",
                    "pygments_lexer": "ipython3",
                    "version": "3.10.0"
                }
            },
            "nbformat": 4,
            "nbformat_minor": 5
        }
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(notebook, f, ensure_ascii=False, indent=1)
        print(f"Created: {filepath} ({len(self.cells)} cells)")

    def cell_count(self):
        """Return the current number of cells."""
        return len(self.cells)

    def summary(self):
        """Print a summary of cell types."""
        md_count = sum(1 for c in self.cells if c["cell_type"] == "markdown")
        code_count = sum(1 for c in self.cells if c["cell_type"] == "code")
        print(f"Total: {len(self.cells)} cells (Markdown: {md_count}, Code: {code_count})")
