import argparse
import markdown
import sys
import os

def convert_md_to_html(input_file, output_file=None):
    """
    Converts a Markdown file to an HTML file.
    """
    if not os.path.exists(input_file):
        print(f"Error: The file '{input_file}' does not exist.")
        sys.exit(1)

    # Read markdown content
    with open(input_file, 'r', encoding='utf-8') as f:
        md_text = f.read()

    # Convert to HTML (including extensions like tables and fenced code blocks)
    html_content = markdown.markdown(
        md_text,
        extensions=['extra', 'codehilite', 'tables', 'toc']
    )

    # Wrap in basic HTML structure
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{os.path.basename(input_file)}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 2rem;
        }}
        pre {{
            background-color: #f6f8fa;
            padding: 16px;
            border-radius: 6px;
            overflow: auto;
        }}
        code {{
            font-family: ui-monospace, SFMono-Regular, SF Mono, Menlo, Consolas, Liberation Mono, monospace;
            background-color: #f6f8fa;
            padding: 0.2em 0.4em;
            border-radius: 6px;
            font-size: 85%;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin-bottom: 1rem;
        }}
        th, td {{
            border: 1px solid #dfe2e5;
            padding: 6px 13px;
        }}
        th {{
            background-color: #f6f8fa;
        }}
        img {{
            max-width: 100%;
        }}
    </style>
    <!-- Add Mermaid JS support -->
    <script type="module">
        import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
        mermaid.initialize({{ startOnLoad: true }});
        
        // Find code blocks that markdown generated with class="mermaid" or language-mermaid
        document.addEventListener("DOMContentLoaded", function() {{
            const codeBlocks = document.querySelectorAll('code.language-mermaid');
            codeBlocks.forEach(block => {{
                const parent = block.parentElement; // Usually a <pre> tag
                const mermaidDiv = document.createElement('div');
                mermaidDiv.className = 'mermaid';
                mermaidDiv.textContent = block.textContent;
                parent.replaceWith(mermaidDiv);
            }});
        }});
    </script>
</head>
<body>
    {html_content}
</body>
</html>"""

    # Determine output filename if not provided
    if not output_file:
        base_name = os.path.splitext(input_file)[0]
        output_file = f"{base_name}.html"

    # Write HTML content
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(full_html)

    print(f"Successfully converted '{input_file}' to '{output_file}'")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert Markdown files to HTML.")
    parser.add_argument("input_file", help="Path to the input Markdown file")
    parser.add_argument("-o", "--output", help="Path to the output HTML file (optional)", default=None)
    
    args = parser.parse_args()
    convert_md_to_html(args.input_file, args.output)
