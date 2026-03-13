# SymDex: Open-Source MCP Code-Indexer

SymDex is a high-performance, privacy-first code indexing tool designed to slash AI agent token usage by up to 97%. It allows your AI coding agents (like Cursor, Windsurf, or custom MCP clients) to "know" your codebase structure without reading entire files every time.

## 🚀 Key Features

- **Context Optimization**: Reduces literal file-reading by AI agents, saving thousands of tokens per lookup.
- **Multi-Language Support**: Powered by Tree-sitter, supporting 12+ languages (Python, JS/TS, Go, Rust, Java, C/C++, etc.).
- **Semantic Search**: Find functions and classes by their *intent* (e.g., "validate email") rather than just their name.
- **Call Graph Tracking**: Understand function dependencies and potential breaking changes automatically.
- **Local & Private**: All indexing and semantic embeddings run locally on your machine.
- **Incremental Indexing**: Uses SHA256 hashing to only re-index changed files.

---

## 🛠️ Technical Stack

- **Parser**: [Tree-sitter](https://tree-sitter.github.io/tree-sitter/) (High-performance AST generation).
- **Database**: [SQLite](https://sqlite.org/) (Local relational storage).
- **Embeddings**: [Sentence-Transformers](https://github.com/UKPLab/sentence-transformers) (`all-MiniLM-L6-v2`) for local semantic search.
- **CLI Framework**: [Typer](https://typer.tiangolo.com/) (Fast and intuitive command-line interface).
- **Server**: [FastMCP](https://github.com/jlowin/fastmcp) for Model Context Protocol integration.
- **Language**: Python 3.10+.

---

## 📦 Installation & Setup

### 1. Install via Pip
```bash
pip install symdex
```

### 2. Index Your Project
Navigate to your project root and run:
```bash
symdex index . --name my_project
```

### 3. Usage Examples
- **Name Search**: `symdex search "login_user"`
- **Semantic Search**: `symdex semantic "handle authentication" --repo my_project`
- **File Outline**: `symdex outline path/to/file.py --repo my_project`
- **Callers**: `symdex callers "validate_email" --repo my_project`

---

## 🔮 Future Roadmap & Use Cases

### Upcoming Features
- **Cross-Repo Indexing**: Link symbols across different microservices or dependencies.
- **Real-time File Watching**: Automatically update the index as you save files.
- **Advanced Graph Visualization**: Export call graphs to Mermaid or interactive UI.
- **Plugin System**: Allow custom parsers for proprietary or legacy languages.
- **Enhanced MCP Tools**: Add "Fix this bug" context tools that automatically pull relevant call-graph nodes.

### Potential Use Cases
- **Legacy Migration**: Quickly map out large, undocumented codebases.
- **Onboarding**: Help new developers find entry points and core logic using natural language.
- **CI/CD Impact Analysis**: Automatically detect which test suites need to run based on changed functions and their callers.
- **Personal Knowledge Base**: Build a searchable library of your own utility functions across all your projects.

---
*Created with ❤️ for the AI-Native Developer community.*
