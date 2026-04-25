# Markdown Resume Creator

一个面向中文技术简历的 Markdown 简历生成器。你只需要维护一份 Markdown 文件，就可以生成带排版样式的 HTML，并可选导出 PDF。

## 关键特性

- 使用 Markdown 编写简历，适合版本管理和反复迭代。
- 自动识别 `基本信息`，生成姓名、电话、邮箱、年龄等页首信息。
- 支持右上角证件照，通过 `--photo` 传入图片路径。
- 针对技术简历优化标题层级：模块标题、公司/岗位、项目标题、项目小节有不同视觉样式。
- 针对论文列表使用更接近 publication list 的字体和编号样式。
- 导出 PDF 时自动关闭浏览器页眉页脚，避免出现文件路径和页码。

## 快速开始

### 1. 安装依赖

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

PDF 导出依赖本机安装 Chrome 或 Chromium。只生成 HTML 时不需要浏览器。

### 2. 使用示例模板生成 HTML

```bash
.venv/bin/python resume_creator.py \
  --input examples/resume-template.md \
  --output-dir generated
```

生成结果：

- `generated/resume.html`

### 3. 同时导出 PDF

```bash
.venv/bin/python resume_creator.py \
  --input examples/resume-template.md \
  --output-dir generated \
  --pdf
```

生成结果：

- `generated/resume.html`
- `generated/resume.pdf`

如果脚本找不到 Chrome，可以手动指定：

```bash
.venv/bin/python resume_creator.py \
  --input examples/resume-template.md \
  --output-dir generated \
  --pdf \
  --chrome-path "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
```

### 4. 添加证件照

```bash
.venv/bin/python resume_creator.py \
  --input examples/resume-template.md \
  --output-dir generated \
  --photo assets/avatar.png \
  --pdf
```

## Markdown 结构约定

推荐从 `examples/resume-template.md` 复制一份开始修改。

### 基本信息

```markdown
## 基本信息

张三

年龄 28

电话 （+86）13800000000

邮箱 zhangsan@example.com
```

### 项目经历

`项目经历` 下第一行如果包含 `|`，会被识别为公司/部门/岗位信息，并使用特殊样式展示。

```markdown
## 项目经历

**某某科技有限公司 | 算法平台部 | 算法工程师 | 2023.07 至今**

### 项目一：企业知识库智能问答系统（2024.01 - 2024.08）

**项目背景：** ...

#### 1. 检索链路建设

...
```

### 实习经历

实习经历下的三级标题会使用公司/岗位样式。

```markdown
## 实习经历

### 某某互联网公司 | 搜索推荐部 | 算法实习生 | 2022.06 - 2022.09

参与推荐召回实验，点击率提升 **6%**。
```

### 发表论文

```markdown
## 发表论文

1. Zhang S, Li M, Wang Q, et al. A practical retrieval augmented generation framework...

2. Zhang S, Chen Y. Learning robust user representations...
```

## 项目结构

```text
.
├── resume_creator.py              # 通用渲染脚本
├── examples/resume-template.md    # 匿名示例简历
├── requirements.txt               # Python 依赖
├── assets/                        # 可放证件照等静态资源
└── generated/                     # 生成结果，默认不纳入版本管理
```

## 发布建议

- 不要提交个人简历、照片、生成后的 PDF/HTML。
- 将自己的简历文件放在项目外，或者复制模板后在本地维护。
- 发布前确认 `generated/`、`.venv/`、个人照片等文件已被 `.gitignore` 排除。
# cv-creator

I want a version-controlled resume that's always ready for people to read, always in a format that looks good on screen and in print.

I want to edit my resume once, and have it look the same in all output formats...

This little script seamlessly converts my CV from Markdown to elegant PDF. Along the way, it generates a great looking HTML file and a good-enough Word file. (The vertical line spacing in the Word file is wonky; to fix it, you'll have to manually reformat everything to be single-spaced.)

## How does it work?

_cv-creator_ takes an enhanced markdown file, converts it to HTML (using [Python-Markdown](https://python-markdown.github.io)), and converts the HTML to PDF thanks to [WeasyPrint](https://weasyprint.org/).

What's that - an enhanced markdown file? Yep, we use [SmartyPants](https://python-markdown.github.io/extensions/smarty/) to do things like convert -- to &endash. How cool is that?!?  

Hey, what?!? Customizing the PDF file?!? Yep, that's right! Take a look at [CSS Paged Media Module Level 3](https://www.w3.org/TR/css-page-3/).

Finally, we use [pdf2docx](https://pypi.org/project/pdf2docx/) to convert the PDF file to Word.

## How to use it?

1. Set up your dev environment.
   2. Install Python 3.11. 
   3. Install packages. 
   4. Install weasyprint: `brew install weasyprint`.
1. Create your CV in Markdown as `cv.md`.
1. Create your resume in Markdown as `resume.md`.
1. Adjust the CSS files.
1. Run the script: `./generate-cv-and-resume.sh`
1. Enjoy the generated output files, `cv.html`, `cv.pdf`, `cv.docx`, `resume.html`, `resume.pdf`, and `resume.docx`. (You might want to manually add some footers or other formatting to the generated Word file.)

## Credit
[Richard Kasperowski](https://kasperowski.com) created this. I was inpired by, and got started by forking, [Romain Ginestou](https://github.com/rginestou) 's [MarkReport](https://github.com/rginestou/MarkReport). Thanks, Romain!

## TODO
Here are some things left to do:

* ~~Replace the LICENSE file.~~
* ~~Remove setup.py.~~
* ~~Clean up my pip database. Start over with the minimum 'pip install's. Create a requirements.txt file.~~
* ~~Rename main.py.~~
* ~~Clean up the original repo and make my first big commit+push.~~
* ~~Move generated files to their own subdir.~~
* ~~Add the rest of my CV to the .md file.~~
* ~~Add a page on my website that embeds the .pdf file from github.com.~~
* ~~Add this project to my CV.~~
* ~~Tweak the style of hyperlinks.~~
* ~~Tweak the fonts so they look more like the ones in the Pages version of my CV.~~
  * ~~H1~~
  * ~~H2~~
  * ~~H3~~
  * ~~body~~
  * ~~footer~~
* ~~Student reviews: italicize so they look like quotes.~~
* ~~Tweak the layout of lists so top-level lists are left-justified.~~
* ~~Tweak the layout of H2 and H3 so they display in caps.~~
* ~~Tweak the page layout so it looks more like the Pages version of my CV.~~
* ~~Italicize book titles and cum laude.~~
* ~~Generate a styled HTML file.~~
* ~~Improve web view.~~
* ~~Refactor: factor-out the common parts of the CSS files.~~
* ~~Generate a Word file.~~
* ~~Improve the Word file. Here's an idea for a hack: generate a 1-page PDF, on a page that's like 1000 inches long. Convert that PDF to Word.~~
* ~~Refactor: main has duplicated code, and it's a little too long.~~
* Automatically generate resume from cv.md. Heuristic: use the first sentence of each section in the CV as the one and only one sentence in the resume.
* Tweak speaking sessions: highlight freshness. First date should be most recent presentation. "Also at" dates should be reverse-chronological order.
* Add private keynotes & sessions.
* Generalize it as a web app?
