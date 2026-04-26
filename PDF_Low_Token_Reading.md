# Reading PDFs with Low Token Usage in Claude

A quick reference guide for token-efficient PDF processing in Claude.

## 1. Use Context-Mode (Best for Large PDFs)

The `context-mode` skill is specifically designed to reduce token consumption when processing large outputs. It uses intelligent indexing and summarization instead of loading full content.

**When to use:**
- Large PDFs (100+ pages)
- Batch processing multiple PDFs
- When you need to extract specific information without reading everything

**How it works:**
- Indexes PDF content efficiently
- Only loads relevant sections into context
- Saves 40-60% tokens on large document analysis

---

## 2. Extract Specific Content Only

Instead of reading the entire PDF, extract just what you need:

- **Text extraction for specific pages** — only read pages 1-5 instead of all 100
- **Search and extract** — use command-line tools (`pdftotext`, `pdfgrep`) to find content first, then pass just the relevant sections to Claude
- **Structured extraction** — use tools to convert PDFs to JSON with only needed fields

**Example workflow:**
```bash
# Extract only page 5-10
pdftotext -f 5 -l 10 document.pdf output.txt

# Search for keyword and extract
pdfgrep -n "keyword" document.pdf
```

---

## 3. Use the PDF Skill with Strategic Extraction

The `pdf` skill in Claude can:
- Extract tables and text efficiently
- Read only the content you request (not the entire file as image)
- Handle specific pages or sections
- Preserve formatting without overhead

**Advantages over image-based reading:**
- Text extraction = ~2-3x fewer tokens than image processing
- No OCR overhead
- Better for structured data (tables, lists)

---

## 4. API-Level Optimization (If Using Claude API)

If you're using Claude API directly:

- **File uploads** — more efficient than base64 encoding
- **Batch API** — process multiple PDFs together for significant token/cost savings
- **Vision API** — less efficient for text-heavy PDFs; use text extraction instead
- **Caching** — reuse same PDF analysis across requests

---

## 5. Pre-process Externally

Before sending to Claude:

- **Convert to markdown** — use `pdftomarkdown` or similar tools
- **Remove formatting** — strip unnecessary whitespace and styling
- **Use OCR selectively** — only for scanned documents (adds ~30% tokens)
- **Compress** — remove redundant content, watermarks, headers/footers

**Recommended tools:**
- `pdftotext` — plain text extraction
- `pdftomarkdown` — markdown conversion
- `pdf2image` + OCR — for scanned documents only
- `ghostscript` — advanced PDF manipulation

---

## Token Comparison (Approximate)

| Method | Token Cost | Speed | Best For |
|--------|-----------|-------|----------|
| Full PDF as image | 15,000-30,000 | Fast | Quick visual review |
| Text extraction | 3,000-8,000 | Fast | Most use cases |
| Context-mode + extraction | 1,000-3,000 | Moderate | Large PDFs, research |
| Batch API processing | -60% savings | Slow | Multiple documents |

---

## Quick Decision Tree

**Is your PDF < 10 pages?**
- Yes → Use PDF skill directly (text extraction)
- No → Continue

**Do you need the whole document analyzed?**
- Yes → Use context-mode skill
- No → Extract specific pages/sections first

**Are you processing 5+ PDFs?**
- Yes → Use Claude API Batch mode (-60% cost)
- No → Use single request with context-mode

---

## Usage Tips for Claude Sessions

### When chatting with Claude:
1. Upload the PDF or reference the file
2. Ask Claude to "extract only [specific content]" instead of reading everything
3. For large PDFs, mention "use context-mode for efficiency"
4. Provide page numbers or sections if you know them

### Example prompts:
```
"Extract the executive summary from pages 1-3 of this PDF"
"Use context-mode to find all mentions of 'revenue' in this 200-page document"
"Convert pages 5-15 to markdown format"
"What are the key findings? (Focus on results section only)"
```

### In your Cowork setup:
- Save this guide in your workspace
- Reference it when working with PDFs
- Adjust Claude's instructions based on your document size
- Keep extracted content in .txt or .md for reuse

---

## Tools & Commands Reference

```bash
# Extract text from PDF
pdftotext document.pdf output.txt

# Extract specific pages (5-10)
pdftotext -f 5 -l 10 document.pdf output.txt

# Convert to markdown
pdftomarkdown document.pdf output.md

# Search for keyword
pdfgrep "keyword" document.pdf

# Count pages
pdfinfo document.pdf | grep Pages

# Extract images only
pdfimages document.pdf image_prefix
```

---

## When to Use Each Approach

| Scenario | Recommended Approach |
|----------|---------------------|
| Research paper (10-30 pages) | Text extraction + context-mode |
| Large report (100+ pages) | Context-mode skill |
| Multiple PDFs | API Batch mode |
| Scanned documents | OCR + text extraction |
| Quick review | PDF skill (visual) |
| Data extraction | Structured extraction + API |
| Academic analysis | Full extraction to markdown |

---

**Last updated:** 2026-04-24
**Version:** 1.0
