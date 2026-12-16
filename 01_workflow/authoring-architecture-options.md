# 讲义文本、数据与渲染架构（方案比较 v0.1）

> 用户已确认：VS Code；每个叶节点独立文本/插图；节点正文含插图位置与图注描述、必要 LaTeX；另有数据管理/编号；希望可以实时组装、插图、公式、渲染。以下是待确认方案，不是已安装/验证的工具链。

## 方案 A：Markdown + YAML 清单 + Quarto（推荐先做小样）

### 内容结构

```text
project/
├── _quarto.yml                  # Quarto 项目与渲染格式
├── project.yml                  # 项目目标、模板、版本、章节入口
├── data/
│   ├── nodes.yml                # ID/父子/排序/类型/状态/锁定/来源 ID
│   ├── sources.yml              # 文献条目、PDF页与印刷页映射
│   ├── claims.yml               # 关键主张→来源锚点/证据级别
│   └── assets.yml               # 图号、ChemDraw源、正文目标位置、状态
├── content/
│   ├── nodes/U001.qmd           # 知识叶节点：正文+LaTeX+图位置
│   ├── nodes/U002.qmd
│   ├── questions/Q001.qmd       # 题干独立文件
│   ├── answers/Q001.qmd         # 答案独立文件
│   └── rubrics/Q001.qmd         # 评分细则独立文件
├── assets/
│   ├── source-crops/            # 论文原图裁剪副本
│   └── chemdraw/                # CDXML/CDX + SVG/PNG 预览
├── build/
│   └── master.qmd               # 由清单与目录生成，可重建、不手改
└── out/v001/                    # HTML预览、DOCX、QA报告
```

节点 `U001.qmd` 只放内容，不放 YAML front matter，避免 Quarto include 把子文件元数据带进主文档。稳定编号、节点状态与来源归属统一放 `nodes.yml`/CSV，避免一份信息维护两次。

插图占位使用可检索 ID，例如：

```markdown
<!-- ASSET:A017 | PLACEHOLDER | source:SRC03 p.4 Fig.2b | target:U001 paragraph 3 -->
![A017：配合物1的配位结构（待替换为ChemDraw）](../../assets/chemdraw/A017-placeholder.svg)
```

公式写在正文 Markdown/LaTeX 中；复杂结构使用 ChemDraw 可编辑源 + SVG/PNG 预览文件，manifest 记录二者关系。教师版引用锚点、数据证据类型保留在侧边 YAML/CSV 中，渲染时可选生成教师注释版或纯讲义版。

### 组装和预览

- `nodes.yml` 维护树状目录、选择状态、顺序及类型。
- 构建脚本按已确认顺序生成 `build/master.qmd`，使用 include 插入各叶节点。
- `quarto preview` 渲染为 HTML 并监听源文件变化，修改节点后浏览器自动刷新。Quarto 文档说明它会监测输入文件/资源并触发文档重渲染。
- 同一构建可用 `format: docx` 生成 Word；Quarto 支持 `reference-doc` 样式模板。最终 Word 需完整渲染/校验，不能因为 HTML 预览好看就假设 DOCX 分页相同。
- Quarto 官方 include 是把子文件内容并入主文档；相对链接按主文档位置解析，因此构建器需生成稳定的资源路径或使用项目根目录路径。

### 优点/风险

**优点**：叶节点与图片独立；公式是文本；HTML 实时预览；同一主源可输出 HTML 与 DOCX；VS Code 有 Quarto 工作流。

**风险/待测试**：本机目前 PATH 未发现 Quarto；需要在用户批准后安装/配置；Word 的 2ChO 模板高度精确，Quarto 单靠样式模板可能无法复刻答题卡、双层边框、固定分页；ChemDraw/OLE 最终要验证渲染兼容。

## 方案 B：纯 Markdown + YAML/CSV + 自建预览器

节点仍用 Markdown，manifest 同方案 A；自建 Python/Node 脚本按树组装 HTML，浏览器文件监听刷新；DOCX 通过 Pandoc 或 python-docx 输出。

**优点**：不依赖 Quarto；数据格式可完全控制。
**风险**：需要自己维护组装器、LaTeX 数学渲染、引用、图编号和 HTML CSS；其维护成本高于使用现成出版系统。

## 方案 C：纯 JSON/YAML 驱动正文

每个节点把段落、句型、图片、公式做成 JSON/YAML 数组，渲染器生成 HTML/DOCX。

**优点**：机器易验证 ID、状态和引用；可强制字段。
**风险**：长篇自然语言编辑体验差；Markdown 内嵌表达式仍需要解析；人工修改容易破坏缩进/转义；不适合作为正文主要格式。

## 推荐判断

**正文用 `.qmd`/Markdown，结构和来源清单用 YAML，图件和 ChemDraw 独立文件，HTML 实时预览，DOCX 按需构建。** 不建议全 JSON。用户确认以 YAML 为管理清单，叶节点以 QMD 为正文文件；编号、来源、状态和资产映射集中放 manifest，避免 front matter 与清单重复。

理由：你的主要工作是文字与段落反复修订，正文需要像 Markdown 一样自然；但编号、来源、锁定和资产关联需要结构化元数据。把“人写的内容”和“机器管理的状态”分开，比让全文都变成 JSON 更合适。

## 工具与用户控制

- 现在已核实本机 PATH 无 `quarto`、`pandoc`、`soffice`、`libreoffice`；所以“实时渲染”目前只是可行方案，不是已可用的功能。
- 下一步可做 2–3 页测试小样：中文正文、两种公式、两张资产（占位图 + ChemDraw SVG）、三级标题、参考来源标注；输出 HTML 和 DOCX，比对内容/图号/公式。
- 安装 Quarto 前先确认用户是否允许；如果不允许，先用 VS Code Markdown 预览，DOCX 暂用现有 2ChO layout skill/模板。
- Quarto 的普通 DOCX 样式参考不取代 `2cho-exam-layout` 的严格终稿排版。试卷/答题卡/评分细则仍交给该技能。

## 官方依据

- Quarto `preview` 会在文档输入/资源改变时重渲染并自动刷新浏览器：<https://quarto.org/docs/cli/preview.html>
- Quarto `include` 可把独立 Markdown/QMD 片段加入主文档，支持纯 Markdown 内容：<https://quarto.org/docs/authoring/includes.html>
- Quarto Word 输出与 Word 样式模板：<https://quarto.org/docs/output-formats/ms-word.html>、<https://quarto.org/docs/output-formats/ms-word-templates.html>
- Pandoc 可读写 Markdown 与 DOCX，并使用 reference.docx；官方也提醒转换不保证保留更丰富格式的所有细节：<https://pandoc.org/MANUAL.html>

本机实际效果、ChemDraw对象保留、中文字体及最终分页均**未验证**，必须通过小样验证后再定稿架构。
