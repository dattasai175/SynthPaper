# 🚀 SynthPaper

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![TypeScript](https://img.shields.io/badge/typescript-5.0+-blue.svg)
![Built with Free APIs](https://img.shields.io/badge/built%20with-Free%20APIs-green.svg)

**The most advanced autonomous LLM-powered research agent of 2025. Generate novel research ideas, perform literature reviews, identify gaps, write code, execute experiments, and draft publication-ready papers—all autonomously.**

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/SynthPaper&type=Date)](https://star-history.com/#yourusername/SynthPaper&Date)

[🌐 Live Demo](https://synthpaper.vercel.app) • [📖 Documentation](https://github.com/yourusername/SynthPaper/wiki) • [💬 Discord](https://discord.gg/your-server) • [🐛 Report Bug](https://github.com/yourusername/SynthPaper/issues)

</div>

---

## ✨ Features

- 🧠 **Intelligent Idea Generation**: AI generates 5-10 novel, specific, and actionable research ideas for any domain
- 📚 **Automated Literature Review**: Scrapes and summarizes top 15-20 recent papers from arXiv, Semantic Scholar, and Google Scholar
- 🔍 **Gap Analysis**: Identifies open research gaps using advanced novelty scoring (ROUGE-L)
- 💻 **Code Generation & Execution**: Writes Python prototypes and executes them in secure sandboxes (Modal.com free tier or Docker)
- 📊 **Results Visualization**: Captures plots, metrics, and experimental results automatically
- 📝 **Paper Drafting**: Generates 1000-1500 word structured papers (Abstract, Introduction, Related Work, Method, Results, Conclusion) ready for arXiv
- 📦 **Multi-Format Export**: Beautiful Markdown reports, PDFs (via WeasyPrint), code archives, and full artifact bundles
- 🔄 **Real-Time Updates**: WebSocket-powered live progress tracking with animated UI
- 🎨 **Modern UI**: Dark/light mode, responsive design, confetti celebrations on completion

## 🎬 Demo

### Hero Animation Description
*An animated hero section featuring:*
- **Pulsing gradient background** transitioning between deep blue and purple
- **Floating research icons** (microscope, beaker, document, code brackets) orbiting the center
- **Typewriter effect** displaying: "Generating novel research ideas..." → "Analyzing 20 papers..." → "Identifying gaps..." → "Writing code..." → "Drafting paper..."
- **Progress rings** animating around each icon as steps complete
- **Particle effects** on completion with confetti burst

### 30-Second Demo Video
*Watch the agent in action:*
1. User enters domain: "sustainable aviation fuel"
2. Agent generates 8 novel ideas (3s)
3. Auto-selects best idea: "Bio-derived kerosene from algae with 40% lower CO₂"
4. Literature review: 18 papers scraped and summarized (12s)
5. Gap identified: "No studies on cold-weather performance"
6. Code generated and executed in sandbox (8s)
7. Results plotted: temperature vs. viscosity curve
8. Paper drafted with full structure (5s)
9. Download buttons appear with confetti animation

[📹 Watch Full Demo Video](https://youtube.com/watch?v=demo)

## 🚀 Quick Start

### One-Click Deploy

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/yourusername/SynthPaper)
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/new?template=https://github.com/yourusername/SynthPaper)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/yourusername/SynthPaper)
[![Open in Cursor](https://img.shields.io/badge/Open%20in-Cursor-000000?logo=cursor)](https://cursor.sh)

### Local Setup

```bash
# Clone repository
git clone https://github.com/yourusername/SynthPaper.git
cd SynthPaper

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys

# Frontend setup
cd ../frontend
npm install
cp .env.example .env.local

# Run with Docker Compose (recommended)
cd ..
docker-compose up --build

# Or run separately:
# Terminal 1: Backend
cd backend && uvicorn api.main:app --reload --port 8000

# Terminal 2: Frontend
cd frontend && npm run dev
```

Visit `http://localhost:5173` and start researching! 🎉

## 🏗️ Architecture

```
┌─────────────────┐
│   React Frontend │  ← Real-time WebSocket updates
└────────┬─────────┘
         │
┌────────▼─────────┐
│   FastAPI Backend │
└────────┬─────────┘
         │
┌────────▼─────────┐
│   CrewAI Agent   │  ← Hierarchical orchestration
│   Orchestration  │
└────────┬─────────┘
         │
    ┌────┴────┬──────────┬──────────┬──────────┐
    │         │          │          │          │
┌───▼───┐ ┌──▼───┐ ┌────▼────┐ ┌───▼───┐ ┌───▼───┐
│Together AI│ │Brave Search│ │arXiv API│ │Modal.com│ │LangSmith│
│  API  │ │Search│ │Semantic │ │Sandbox│ │ Logging │
└───────┘ └──────┘ └─────────┘ └───────┘ └────────┘
```

## 📁 Project Structure

```
SynthPaper/
├── backend/
│   ├── agents/          # CrewAI agents (idea generator, reviewer, etc.)
│   ├── tools/           # Research tools (search, PDF, code execution)
│   ├── utils/           # Prompts, rendering, evaluation
│   ├── api/             # FastAPI routes and WebSocket
│   └── crew.py          # Main orchestration
├── frontend/
│   ├── src/
│   │   ├── components/  # React components
│   │   └── lib/         # API client
│   └── public/
└── docker-compose.yml
```

## 🔧 Configuration

### Required API Keys (All Free!)

Create `.env` in `backend/`:

```env
# LLM Provider (choose at least one)
# Primary: Together AI - Free $25 credits, no credit card required
# Get key at: https://api.together.xyz
TOGETHER_API_KEY=your_together_api_key_here

# Fallback: Hugging Face - Free tier
# Get key at: https://huggingface.co/settings/tokens
HUGGINGFACE_API_KEY=your_huggingface_api_key_here

# Search APIs
# Primary: Brave Search - Free 2,000 queries/month, no credit card required
# Get key at: https://brave.com/search/api/
BRAVE_API_KEY=your_brave_api_key_here

# Optional: Semantic Scholar (works without key, but better rate limits with key)
SEMANTIC_SCHOLAR_API_KEY=your_semantic_scholar_api_key_here

# Code Execution
# Uses Docker (100% free, no API keys required)
# Just install Docker: https://docs.docker.com/get-docker/
# Optional: Modal.com (requires function deployment setup)
# MODAL_API_KEY=your_modal_api_key_here

# Logging (optional)
HELICONE_API_KEY=your_helicone_key
LANGCHAIN_API_KEY=your_langsmith_key

# PDF Rendering (No API key needed for WeasyPrint)
```

**💰 Total Cost: $0** - All APIs have free tiers that don't require credit cards!

## 🎯 Usage

1. **Enter Domain**: Type your research domain (e.g., "quantum battery materials")
2. **Generate Ideas**: Agent creates 5-10 novel research ideas
3. **Select Idea**: Choose the best one (or let AI auto-select)
4. **Literature Review**: Agent scrapes and summarizes 15-20 papers
5. **Gap Analysis**: Identifies open research questions
6. **Experiment**: Generates and executes prototype code
7. **Paper Draft**: Creates publication-ready paper structure
8. **Download**: Export Markdown, PDF, code, or full bundle

## 🧪 Example Output

**Domain**: "Urban heat island mitigation"

**Generated Idea**: "Dynamic reflective paint systems using phase-change materials that adapt to temperature"

**Literature Review**: 18 papers summarized, 3 key gaps identified

**Experiment**: Python simulation of heat absorption reduction (15% improvement)

**Paper**: 1,247-word structured paper with Abstract, Introduction, Related Work, Method, Results, Conclusion

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LLM**: [Together AI](https://api.together.xyz) (free $25 credits) & [Hugging Face](https://huggingface.co) (free tier)
- Powered by [CrewAI](https://github.com/joaomdmoura/crewAI)
- **Search**: [Brave Search](https://brave.com/search/api/) (free 2K/month), [arXiv](https://arxiv.org), [Semantic Scholar](https://www.semanticscholar.org)
- **Code execution**: Docker (100% free, self-hosted) - no API keys needed!
- UI components: [ShadCN/ui](https://ui.shadcn.com)

**🎉 100% Free to Run** - No credit cards required for any service!

## 📊 Stats

![GitHub stars](https://img.shields.io/github/stars/yourusername/SynthPaper?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/SynthPaper?style=social)
![GitHub issues](https://img.shields.io/github/issues/yourusername/SynthPaper)
![GitHub pull requests](https://img.shields.io/github/issues-pr/yourusername/SynthPaper)

---

<div align="center">

**⭐ Star this repo if you find it useful! ⭐**

Made with ❤️ by the research community

[Report Bug](https://github.com/yourusername/SynthPaper/issues) • [Request Feature](https://github.com/yourusername/SynthPaper/issues) • [Join Discord](https://discord.gg/your-server)

</div>

