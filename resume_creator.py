import argparse
import re
import shutil
import subprocess
from pathlib import Path

import markdown


DEFAULT_INPUT = Path("examples/resume-template.md")
DEFAULT_OUTPUT_DIR = Path("generated")
DEFAULT_HTML_NAME = "resume.html"
DEFAULT_PDF_NAME = "resume.pdf"


def extract_basic_info(text):
    match = re.search(r"##\s*基本信息\s*(.*?)(?=\n##\s|\Z)", text, re.S)
    if not match:
        return {"name": "未命名", "phone": "", "email": "", "age": ""}, text

    section = match.group(1)
    remaining = text[: match.start()] + text[match.end() :]
    lines = [line.strip() for line in section.splitlines() if line.strip()]

    info = {"name": "未命名", "phone": "", "email": "", "age": ""}
    if lines:
        info["name"] = lines[0]

    for line in lines[1:]:
        if line.startswith("电话"):
            info["phone"] = line.replace("电话", "", 1).strip()
        elif line.startswith("邮箱"):
            info["email"] = line.replace("邮箱", "", 1).strip()
        elif line.startswith("年龄"):
            info["age"] = line.replace("年龄", "", 1).strip()

    return info, remaining.strip()


def build_contact_items(info):
    items = []
    if info.get("phone"):
        items.append(("电话", info["phone"]))
    if info.get("email"):
        items.append(("邮箱", info["email"]))
    if info.get("age"):
        items.append(("年龄", info["age"]))
    return items


def normalize_heading_markup(html):
    return re.sub(
        r"<h([2-4])>(.*?)</h\1>",
        lambda match: f"<h{match.group(1)}>{re.sub(r'</?strong>', '', match.group(2))}</h{match.group(1)}>",
        html,
        flags=re.S,
    )


def enhance_sections(html):
    html = re.sub(
        r"<h2>发表论文</h2>\s*<ol>(.*?)</ol>",
        r'<section class="publications-section"><h2>发表论文</h2><ol class="publications-list">\1</ol></section>',
        html,
        flags=re.S,
    )
    html = re.sub(
        r"(<h2>项目经历</h2>\s*)<p>(.*?)</p>",
        lambda match: (
            f'{match.group(1)}<p class="company-role">{re.sub(r"</?strong>", "", match.group(2))}</p>'
            if "|" in match.group(2)
            else match.group(0)
        ),
        html,
        count=1,
        flags=re.S,
    )
    html = re.sub(
        r"(<h2>实习经历</h2>\s*)(.*?)(?=(<section class=\"publications-section\">|<h2>|\Z))",
        lambda match: match.group(1)
        + re.sub(
            r"<h3>(.*?)</h3>",
            r'<h3 class="experience-role">\1</h3>',
            match.group(2),
            flags=re.S,
        ),
        html,
        flags=re.S,
    )
    return html


def render_body(markdown_text):
    html = markdown.markdown(markdown_text, extensions=["extra", "sane_lists"])
    html = normalize_heading_markup(html)
    return enhance_sections(html)


def image_uri(photo):
    if not photo:
        return ""
    photo_path = Path(photo).expanduser().resolve()
    if not photo_path.exists():
        raise FileNotFoundError(f"Photo not found: {photo_path}")
    return photo_path.as_uri()


def build_html(info, body_html, title, photo=None):
    contact_html = "".join(
        f'<div class="meta-line"><span class="meta-label">{label}</span><span class="meta-value">{value}</span></div>'
        for label, value in build_contact_items(info)
    )
    photo_html = (
        f'<img class="profile-photo" src="{image_uri(photo)}" alt="{info["name"]}照片">'
        if photo
        else ""
    )
    title_text = title or f"{info['name']} - 简历"

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_text}</title>
  <style>
    @page {{
      size: A4;
      margin: 16mm 18mm;
    }}

    * {{
      box-sizing: border-box;
    }}

    body {{
      margin: 0;
      color: #1f2937;
      font-family: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
      font-size: 12.5px;
      line-height: 1.55;
      background: #ffffff;
    }}

    .page {{
      width: 100%;
      margin: 0 auto;
    }}

    .header {{
      display: flex;
      align-items: stretch;
      justify-content: space-between;
      gap: 20px;
      border-bottom: 2px solid #2563eb;
      padding-bottom: 10px;
      margin-bottom: 16px;
    }}

    .header-main {{
      flex: 1;
      min-width: 0;
      min-height: 118px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .name {{
      margin: 0;
      font-size: 34px;
      font-weight: 700;
      color: #111827;
      letter-spacing: 0.8px;
    }}

    .meta {{
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 0;
      font-size: 12px;
      color: #334155;
      line-height: 1.4;
      word-break: break-word;
    }}

    .meta-line {{
      display: flex;
      align-items: baseline;
      gap: 8px;
      padding: 0 12px;
    }}

    .meta-line:first-child {{
      padding-left: 0;
    }}

    .meta-line + .meta-line {{
      border-left: 2px solid #93c5fd;
    }}

    .meta-label {{
      color: #2563eb;
      font-weight: 700;
      flex: 0 0 auto;
    }}

    .meta-value {{
      color: #334155;
    }}

    .profile-photo {{
      width: 88px;
      height: 118px;
      object-fit: cover;
      object-position: center;
      border: 1px solid #bfdbfe;
      box-shadow: 0 0 0 3px #eff6ff;
      flex: 0 0 auto;
    }}

    .resume-body h1 {{
      display: none;
    }}

    h2 {{
      display: flex;
      align-items: center;
      gap: 8px;
      margin: 18px 0 10px;
      padding-bottom: 6px;
      font-size: 15px;
      font-weight: 700;
      color: #1d4ed8;
      border-bottom: 2px solid #2563eb;
      letter-spacing: 0.4px;
    }}

    h2::before {{
      content: "";
      width: 4px;
      height: 16px;
      border-radius: 999px;
      background: linear-gradient(180deg, #2563eb 0%, #60a5fa 100%);
      flex: 0 0 auto;
    }}

    h3 {{
      margin: 14px 0 8px;
      padding: 0 0 6px 0;
      font-size: 13.5px;
      font-weight: 700;
      color: #0f172a;
      border-bottom: 1.5px solid #93c5fd;
      letter-spacing: 0.2px;
      break-after: avoid-page;
      page-break-after: avoid;
    }}

    h4 {{
      display: block;
      margin: 10px 0 4px;
      padding: 0 0 0 10px;
      font-size: 12.5px;
      font-weight: 700;
      color: #1e40af;
      border-left: 3px solid #93c5fd;
      border-radius: 0;
      break-after: avoid-page;
      page-break-after: avoid;
    }}

    .company-role,
    .experience-role {{
      margin: 10px 0 8px;
      padding: 8px 12px;
      font-size: 12.6px;
      font-weight: 700;
      color: #0f172a;
      background: linear-gradient(90deg, #eff6ff 0%, #f8fbff 100%);
      border-left: 4px solid #3b82f6;
      border-radius: 8px;
      box-shadow: inset 0 0 0 1px #dbeafe;
    }}

    .experience-role {{
      border-bottom: 0;
      letter-spacing: 0.1px;
    }}

    .company-role {{
      text-align: left;
    }}

    h3 + p,
    h4 + p,
    .company-role + h3,
    .experience-role + p {{
      break-before: avoid-page;
      page-break-before: avoid;
    }}

    p {{
      margin: 4px 0;
      text-align: justify;
      orphans: 3;
      widows: 3;
    }}

    ul, ol {{
      margin: 4px 0 8px 18px;
      padding: 0;
    }}

    li {{
      margin: 2px 0;
    }}

    .publications-section {{
      margin-top: 4px;
    }}

    .publications-section h2 {{
      margin-bottom: 8px;
    }}

    .publications-list {{
      margin: 0;
      padding-left: 22px;
      list-style: decimal;
    }}

    .publications-list li {{
      margin: 0 0 10px 0;
      padding-left: 4px;
    }}

    .publications-list li::marker {{
      color: #2563eb;
      font-weight: 700;
    }}

    .publications-list p {{
      margin: 0;
      color: #334155;
      font-size: 11.6px;
      line-height: 1.6;
      text-align: left;
      font-family: "Times New Roman", "Georgia", "Songti SC", "STSong", "PingFang SC", serif;
    }}

    strong {{
      color: #111827;
    }}

    code {{
      font-family: "SFMono-Regular", "Menlo", monospace;
      font-size: 0.92em;
      background: #f3f4f6;
      padding: 0 3px;
      border-radius: 3px;
    }}

    .resume-body > *:first-child {{
      margin-top: 0;
    }}

    .resume-body h2 + h3 {{
      margin-top: 6px;
    }}

    h3 strong,
    h4 strong {{
      font-weight: 700;
      color: inherit;
    }}
  </style>
</head>
<body>
  <div class="page">
    <header class="header">
      <div class="header-main">
        <h1 class="name">{info['name']}</h1>
        <div class="meta">{contact_html}</div>
      </div>
      {photo_html}
    </header>
    <main class="resume-body">
      {body_html}
    </main>
  </div>
</body>
</html>
"""


def find_chrome(explicit_path=None):
    if explicit_path:
        return explicit_path

    candidates = [
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        shutil.which("chrome"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
    ]
    return next((candidate for candidate in candidates if candidate and Path(candidate).exists()), None)


def export_pdf(html_file, pdf_file, chrome_path=None):
    chrome = find_chrome(chrome_path)
    if not chrome:
        raise RuntimeError("Chrome/Chromium not found. Install it or pass --chrome-path.")

    command = [
        chrome,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        html_file.resolve().as_uri(),
    ]
    subprocess.run(command, check=True)


def parse_args():
    parser = argparse.ArgumentParser(description="Render a Markdown resume to styled HTML/PDF.")
    parser.add_argument("-i", "--input", type=Path, default=DEFAULT_INPUT, help="Markdown resume path.")
    parser.add_argument("-o", "--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR, help="Output directory.")
    parser.add_argument("--html-name", default=DEFAULT_HTML_NAME, help="Generated HTML filename.")
    parser.add_argument("--pdf-name", default=DEFAULT_PDF_NAME, help="Generated PDF filename.")
    parser.add_argument("--title", default=None, help="HTML document title.")
    parser.add_argument("--photo", type=Path, default=None, help="Optional profile photo path.")
    parser.add_argument("--pdf", action="store_true", help="Also export PDF with Chrome/Chromium.")
    parser.add_argument("--chrome-path", default=None, help="Optional Chrome/Chromium executable path.")
    return parser.parse_args()


def main():
    args = parse_args()
    source = args.input.expanduser().resolve()
    output_dir = args.output_dir.expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    text = source.read_text(encoding="utf-8")
    info, body_markdown = extract_basic_info(text)
    html = build_html(info, render_body(body_markdown), args.title, args.photo)

    html_file = output_dir / args.html_name
    html_file.write_text(html, encoding="utf-8")
    print(f"Wrote {html_file}")

    if args.pdf:
        pdf_file = output_dir / args.pdf_name
        export_pdf(html_file, pdf_file, args.chrome_path)
        print(f"Wrote {pdf_file}")


if __name__ == "__main__":
    main()
