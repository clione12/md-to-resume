# Markdown Resume Creator

一个面向中文技术简历的 Markdown 简历生成器。你只需要维护一份 Markdown 文件，就可以生成带排版样式的 HTML，并可选导出 PDF。

## 效果预览

<p align="center">
  <img src="docs/resume-preview.png" alt="PDF 简历预览" width="420">
</p>

## 关键特性

- 使用 Markdown 编写简历，适合版本管理和反复迭代。
- 自动识别 `基本信息`，生成姓名、电话、邮箱、年龄等页首信息。
- 支持右上角证件照，通过 `--photo` 传入图片路径。
- 针对技术简历优化标题层级：模块标题、公司/岗位、项目标题、项目小节有不同视觉样式。
- 针对论文列表使用更接近 publication list 的字体和编号样式。
- 导出 PDF 时自动关闭浏览器页眉页脚，避免出现文件路径和页码。

## 快速开始

### 1. 前置依赖

需要准备：

- Python 3.9 或更高版本
- Chrome 或 Chromium，用于导出 PDF
- `pip` 和 Python 虚拟环境工具

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

PDF 导出依赖本机安装 Chrome 或 Chromium。只生成 HTML 时不需要浏览器。

macOS 可以用 Homebrew 安装 Chrome：

```bash
brew install --cask google-chrome
```

Linux 可以安装 Chromium：

```bash
sudo apt-get update
sudo apt-get install -y chromium-browser
```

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
├── docs/resume-preview.png        # README 中展示的 PDF 预览图
├── requirements.txt               # Python 依赖
├── assets/                        # 可放证件照等静态资源
└── generated/                     # 生成结果，默认不纳入版本管理
```

## 配置文件

- `requirements.txt`：Python 依赖，目前只需要 `Markdown`。
- `.gitignore`：默认忽略 `.venv/`、`generated/`、PDF、docx 和个人图片资源。
- `examples/resume-template.md`：匿名示例简历，可复制后作为自己的简历起点。

## 验证命令

安装依赖后，可以运行下面的命令验证项目是否工作正常：

```bash
.venv/bin/python resume_creator.py \
  --input examples/resume-template.md \
  --output-dir generated \
  --pdf
```

预期输出：

```text
generated/resume.html
generated/resume.pdf
```

## 发布建议

- 不要提交个人简历、照片、生成后的 PDF/HTML。
- 将自己的简历文件放在项目外，或者复制模板后在本地维护。
- 发布前确认 `generated/`、`.venv/`、个人照片等文件已被 `.gitignore` 排除。
