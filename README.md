# 🚀 AI Content Creator Assistant
### *Transform Ideas into Viral Scripts in Minutes!*

> **Ever wondered how top creators consistently produce engaging content?** This AI-powered assistant reverse-engineers their secret sauce! 🎯
> 
> Generate professional Reels scripts that **mimic the exact style** of successful creators while researching the latest trends in real-time. No more writer's block, no more guessing what works!

## 🧠 The Magic Behind the Scenes

Powered by **Agno 2.1.8** - a cutting-edge AI agent framework that orchestrates:
- 🤖 **GPT-4o-mini** for intelligent content generation
- 🔍 **Real-time web research** for trending topics
- 📚 **Creator DNA analysis** from thousands of successful scripts
- 🎨 **Multiple interfaces** (web app, CLI, AgentOS) for every workflow

*Think of it as having a team of copywriters, researchers, and style analysts working 24/7!*

## 🎯 What Makes This Special?

### � **Style Cloning Technology**
Analyzes thousands of words from **Jeff Nippard**, **Kallaway**, and **Rourke Heath** to replicate their unique voice and engagement patterns.

### � **Lightning-Fast Research**
No more manual Google searches! The AI instantly finds current trends, stats, and hook-worthy information using Tavily's real-time web scraping.

### � **Hook Generation Machine**
Generates 5-7 attention-grabbing opening lines per topic. Pick the one that resonates, then watch the AI craft a complete viral-ready script!

### � **Global Ready**
Seamlessly switch between English and Portuguese - perfect for international content creators.

### 📈 **Production Analytics**
Track word counts, reading time, and script performance metrics. Export as styled HTML or clean text files.

### 🎨 **Multiple Workflows**
- **Quick & Visual**: Streamlit web interface
- **Power User**: Command-line tools  
- **Professional**: AgentOS for advanced management

## ⚡ Get Started in 3 Minutes!

### 🛠️ **Step 1: Install the App**
```bash
# One command to rule them all
pip install -r requirements.txt
```

### 🔑 **Step 2: Get Your API Superpowers**
Create a `.env` file and add your keys:
```env
OPENAI_API_KEY=sk-your-openai-key     # The brain 🧠
TAVILY_API_KEY=tvly-your-tavily-key   # The researcher 🔍  
GROQ_API_KEY=gsk-your-groq-key        # The transcriber 🎤
```
*Don't have keys? Get them free: [OpenAI](https://platform.openai.com/api-keys) • [Tavily](https://tavily.com) • [Groq](https://console.groq.com)*

### 🎥 **Step 3: Enable Video Processing** *(Optional)*
```bash
# Windows
winget install ffmpeg

# macOS  
brew install ffmpeg

# Linux
sudo apt install ffmpeg
```

## 💻 Usage Options

### 🌟 **Web Interface** *(Recommended)*
```bash
streamlit run streamlit_app.py
```
**→** `http://localhost:8501` • Bilingual UI • Visual progress • Export options

![Streamlit Home Interface](assets/home.png)

### ⚡ **Command Line**
```bash
python copywriter_cli.py
```
Fast terminal interface for batch processing

### 🏢 **AgentOS Interface**
```bash
python agent.py
```
**→** `http://localhost:7777` • Full agent management • Real-time chat

## 🎯 Hook Generation in Action

The AI generates multiple engaging hooks for any topic, letting you choose the perfect opener:

![Hook Generation Example](assets/hooks_generation.png)

## 🎤 Expand Your Creator Arsenal

**Want to add your favorite creator?** Transform any video content into style templates:

```bash
python transcripter.py
```

**🎬 The Magic Process:**
1. Drop videos into `videos/creator_name/` folder  
2. AI extracts crystal-clear audio with FFmpeg
3. Whisper transcribes every word with 99%+ accuracy
4. New creator style instantly available across all interfaces!

*Imagine cloning the writing style of MrBeast, Emma Chamberlain, or your industry's top influencer!*

## 🧬 The Science of Going Viral

### 🔬 **Phase 1: Intelligence Gathering**
AI scours the web for the hottest trends, statistics, and conversation starters about your topic. *Think Google search on steroids!*

### 🎭 **Phase 2: Style DNA Extraction** 
Analyzes thousands of words from your chosen creator to understand their:
- Sentence structure patterns 📝
- Emotional triggers 🎯  
- Engagement techniques 🎪
- Unique voice characteristics 🗣️

### 🎣 **Phase 3: Hook Factory**
Generates 5-7 scroll-stopping opening lines tailored to your topic and creator style. *The make-or-break moment!*

### ✍️ **Phase 4: Script Mastery**
Crafts a complete 150-250 word script that sounds exactly like your chosen creator would write it. *It's like having them as your ghostwriter!*

## 📁 Project Structure

```
├── streamlit_app.py          # 🌟 Main Streamlit interface
├── copywriter_cli.py         # Command line interface  
├── agent.py                 # AgentOS interface
├── transcripter.py          # Video transcription tool
├── transcription_reader.py   # Transcription utilities
├── prompts/copywriter.md    # AI agent instructions
├── transcriptions.json      # Creator transcription database
├── videos/                  # Video files for transcription
│   ├── jeffnippard/
│   ├── kallaway/
│   └── rourkeheath/
└── .env                     # API keys configuration
```

### 🎯 **Customize the AI Brain**
Edit `prompts/copywriter.md` to fine-tune:
- Writing style preferences
- Target audience focus  
- Content structure rules
- Industry-specific knowledge


### �🚨 **Common Issues & Quick Fixes**

| Problem | Solution |
|---------|----------|
| 🔑 **"Missing API keys"** | Check your `.env` file has all 3 keys |
| 🌐 **Streamlit won't start** | Try `streamlit run streamlit_app.py --server.port 8503` |  
| 📦 **Import errors** | Run `pip install -r requirements.txt` again |
| 🎥 **FFmpeg issues** | Reinstall: `winget uninstall ffmpeg && winget install ffmpeg` |


---

## 🎊 **Ready to Create Content That Converts?**

**Stop guessing what works.** Start creating like the pros do. 

```bash
# Your viral content journey starts here
git clone this-repo
streamlit run streamlit_app.py
# Watch the magic happen! ✨
```

### 🏆 **What You'll Achieve:**
- ⚡ **10x faster** content creation  
- 🎯 **Higher engagement** with proven styles
- � **Consistent quality** across all your content
- 🧠 **Data-driven insights** from top creators

---

*📄 This project is for educational and research purposes. Create responsibly and always add your unique voice to AI-generated content!*

**⭐ Found this helpful? Star the repo and share it with fellow creators!**
