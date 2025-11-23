"""
Markdown to PDF rendering using WeasyPrint.
"""
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration
import markdown
from markdown.extensions import codehilite, fenced_code, tables
import os
from pathlib import Path
from typing import Optional


def markdown_to_html(markdown_content: str) -> str:
    """
    Convert Markdown to HTML.
    """
    extensions = [
        "codehilite",
        "fenced_code",
        "tables",
        "toc",
        "nl2br",
    ]
    
    html = markdown.markdown(
        markdown_content,
        extensions=extensions,
        extension_configs={
            "codehilite": {
                "css_class": "highlight",
                "use_pygments": True,
            }
        },
    )
    
    # Wrap in a styled HTML document
    styled_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            @page {{
                size: A4;
                margin: 2cm;
            }}
            body {{
                font-family: 'Georgia', 'Times New Roman', serif;
                font-size: 11pt;
                line-height: 1.6;
                color: #333;
            }}
            h1 {{
                font-size: 24pt;
                margin-top: 1em;
                margin-bottom: 0.5em;
                color: #2c3e50;
                border-bottom: 2px solid #3498db;
                padding-bottom: 0.3em;
            }}
            h2 {{
                font-size: 18pt;
                margin-top: 1.5em;
                margin-bottom: 0.5em;
                color: #34495e;
            }}
            h3 {{
                font-size: 14pt;
                margin-top: 1em;
                margin-bottom: 0.5em;
                color: #555;
            }}
            p {{
                margin: 0.8em 0;
                text-align: justify;
            }}
            code {{
                background-color: #f4f4f4;
                padding: 2px 4px;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
                font-size: 10pt;
            }}
            pre {{
                background-color: #f8f8f8;
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 1em;
                overflow-x: auto;
                font-size: 9pt;
            }}
            pre code {{
                background-color: transparent;
                padding: 0;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
                margin: 1em 0;
            }}
            th, td {{
                border: 1px solid #ddd;
                padding: 8px;
                text-align: left;
            }}
            th {{
                background-color: #3498db;
                color: white;
                font-weight: bold;
            }}
            blockquote {{
                border-left: 4px solid #3498db;
                margin: 1em 0;
                padding-left: 1em;
                color: #555;
                font-style: italic;
            }}
            ul, ol {{
                margin: 0.8em 0;
                padding-left: 2em;
            }}
            li {{
                margin: 0.3em 0;
            }}
            .highlight {{
                background-color: #fffacd;
                padding: 0.2em;
            }}
        </style>
    </head>
    <body>
        {html}
    </body>
    </html>
    """
    
    return styled_html


def markdown_to_pdf(
    markdown_content: str,
    output_path: str,
    title: Optional[str] = None,
) -> str:
    """
    Convert Markdown to PDF using WeasyPrint.
    
    Args:
        markdown_content: Markdown content to convert
        output_path: Path to save PDF
        title: Optional title for the document
    
    Returns:
        Path to the generated PDF
    """
    # Ensure output directory exists
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Convert markdown to HTML
    html_content = markdown_to_html(markdown_content)
    
    # Add title if provided
    if title:
        html_content = html_content.replace(
            "<body>",
            f"<body><h1>{title}</h1>",
            1,
        )
    
    # Generate PDF
    font_config = FontConfiguration()
    HTML(string=html_content).write_pdf(
        output_path,
        font_config=font_config,
    )
    
    return output_path


def create_full_report_markdown(
    domain: str,
    idea: str,
    literature_review: dict,
    gap: str,
    experiment: dict,
    results: dict,
    paper: str,
) -> str:
    """
    Create a complete Markdown report.
    """
    report = f"""# Autonomous Research Report

**Domain:** {domain}  
**Generated:** {results.get('timestamp', 'N/A')}

---

## Research Idea

{idea}

---

## Literature Review

### Summary
{literature_review.get('summary', 'N/A')}

### Papers Reviewed
{literature_review.get('paper_count', 0)} papers analyzed

### Key Findings
{literature_review.get('key_findings', 'N/A')}

---

## Research Gap Identified

{gap}

---

## Experimental Plan

{experiment.get('plan', 'N/A')}

### Code
```python
{experiment.get('code', '# Code not available')}
```

---

## Results

{results.get('summary', 'N/A')}

### Visualizations
{results.get('plots', 'No plots generated')}

---

## Generated Paper

{paper}

---

## Artifacts

- **Code:** Available in code archive
- **Plots:** Included in results section
- **Full Paper:** See Generated Paper section above

---

*Generated by SynthPaper*
"""
    
    return report

