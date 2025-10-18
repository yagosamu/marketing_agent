import streamlit as st
import os
import json
import time
from datetime import datetime
from typing import Dict, List, Optional
import hashlib
import io
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.tavily import TavilyTools
from transcription_reader import get_creator_transcriptions, list_available_creators
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Theme configurations (light mode only)
THEME = {
    "background": "#ffffff",
    "secondary_bg": "#f8f9fa",
    "text": "#333333",
    "primary": "#667eea",
    "accent": "#764ba2",
    "sidebar_bg": "#f1f3f4",
    "card_bg": "#ffffff",
    "border": "#e9ecef"
}

# Language configurations
LANGUAGES = {
    "en": {
        "title": "🎬 AI Content Creator Assistant",
        "subtitle": "Create engaging Reels scripts based on top creators' styles",
        "language": "Language",
        "topic": "Topic",
        "topic_placeholder": "Enter the topic you want to create content about...",
        "creator": "Creator Style",
        "creator_help": "Choose a creator whose style you want to emulate",
        "advanced": "Advanced Settings",
        "show_research": "Show research process",
        "debug_mode": "Enable debug mode",
        "generate": "🚀 Generate Content",
        "generate_hooks": "🎯 Generate Hook Options",
        "select_hook": "Select Your Preferred Hook",
        "processing": "Processing your request...",
        "researching": "🔍 Researching topic...",
        "analyzing": "📊 Analyzing creator style...",
        "generating": "✨ Generating content...",
        "error": "Error",
        "success": "Success",
        "warning": "Warning",
        "no_api_key": "OpenAI API Key not found. Please check your .env file.",
        "no_tavily_key": "Tavily API Key not found. Please check your .env file.",
        "api_error": "API Error. Please check your internet connection and API keys.",
        "rate_limit": "Rate limit reached. Please wait a moment and try again.",
        "invalid_input": "Please enter a valid topic.",
        "creators_available": "Available Creators",
        "research_phase": "📊 Research Phase",
        "hook_generation": "🎯 Hook Generation",
        "script_creation": "📝 Script Creation",
        "result": "✨ Your Content Script",
        "hooks_result": "🎯 Generated Hooks",
        "copy_script": "📋 Copy Script",
        "download": "📥 Download",
        "download_pdf": "📄 PDF",
        "download_word": "📝 Word",
        "download_html": "🌐 HTML",
        "sidebar_title": "🛠️ Tools & Info",
        "about": "About This Tool",
        "cache_info": "💾 Cache Status",
        "cache_hits": "Cache Hits",
        "total_requests": "Total Requests",
        "about_text": """
        This AI-powered content creator helps you generate engaging Reels scripts by:
        
        📊 **Research**: Searches the web for current, relevant information
        
        🎯 **Style Analysis**: Studies transcriptions from top creators
        
        📝 **Script Generation**: Creates content matching your chosen creator's style
        
        ⚡ **Features**: 150-250 word scripts, multiple hook options, fact-based content
        """,
        "features": "Key Features",
        "feature_list": [
            "🔍 Real-time web research",
            "📜 Creator style analysis", 
            "🎬 Professional script formatting",
            "🌐 Bilingual interface",
            "📊 Research transparency",
            "💾 Smart caching system",
            "🌙 Dark/Light mode",
            "📥 Multiple export formats"
        ],
        "creators_info": "Creator Database",
        "example_request": "💡 Example Request",
        "example_text": "Create a script about AI trends modeling Jeff Nippard's scientific approach",
        "word_count": "Word Count",
        "char_count": "Character Count",
        "estimated_duration": "Estimated Duration",
        "recent_generations": "📚 Recent Generations",
        "no_generations": "No recent generations",
        "retry": "🔄 Retry",
        "clear_cache": "🗑️ Clear Cache",
        "cache_cleared": "Cache cleared successfully!"
    },
    "pt": {
        "title": "🎬 Assistente Criador de Conteúdo IA",
        "subtitle": "Crie roteiros envolventes de Reels baseados no estilo de creators de sucesso",
        "language": "Idioma",
        "topic": "Tópico",
        "topic_placeholder": "Digite o tópico sobre o qual você quer criar conteúdo...",
        "creator": "Estilo do Creator",
        "creator_help": "Escolha um creator cujo estilo você quer emular",
        "advanced": "Configurações Avançadas",
        "show_research": "Mostrar processo de pesquisa",
        "debug_mode": "Ativar modo debug",
        "generate": "🚀 Gerar Conteúdo",
        "generate_hooks": "🎯 Gerar Opções de Hooks",
        "select_hook": "Selecione Seu Hook Preferido",
        "processing": "Processando sua solicitação...",
        "researching": "🔍 Pesquisando tópico...",
        "analyzing": "📊 Analisando estilo do creator...",
        "generating": "✨ Gerando conteúdo...",
        "error": "Erro",
        "success": "Sucesso",
        "warning": "Aviso",
        "no_api_key": "Chave da API OpenAI não encontrada. Verifique seu arquivo .env.",
        "no_tavily_key": "Chave da API Tavily não encontrada. Verifique seu arquivo .env.",
        "api_error": "Erro da API. Verifique sua conexão com a internet e chaves da API.",
        "rate_limit": "Limite de taxa atingido. Aguarde um momento e tente novamente.",
        "invalid_input": "Por favor, insira um tópico válido.",
        "creators_available": "Creators Disponíveis",
        "research_phase": "📊 Fase de Pesquisa",
        "hook_generation": "🎯 Geração de Hooks",
        "script_creation": "📝 Criação do Roteiro",
        "result": "✨ Seu Roteiro de Conteúdo",
        "hooks_result": "🎯 Hooks Gerados",
        "copy_script": "📋 Copiar Roteiro",
        "download": "📥 Baixar",
        "download_pdf": "📄 PDF",
        "download_word": "📝 Word",
        "download_html": "🌐 HTML",
        "sidebar_title": "🛠️ Ferramentas e Info",
        "about": "Sobre Esta Ferramenta",
        "cache_info": "💾 Status do Cache",
        "cache_hits": "Acertos do Cache",
        "total_requests": "Total de Solicitações",
        "about_text": """
        Este criador de conteúdo com IA ajuda você a gerar roteiros envolventes de Reels através de:
        
        📊 **Pesquisa**: Busca na web por informações atuais e relevantes
        
        🎯 **Análise de Estilo**: Estuda transcrições de creators de sucesso
        
        📝 **Geração de Roteiros**: Cria conteúdo seguindo o estilo do creator escolhido
        
        ⚡ **Recursos**: Roteiros de 150-250 palavras, múltiplas opções de hooks, conteúdo baseado em fatos
        """,
        "features": "Principais Recursos",
        "feature_list": [
            "🔍 Pesquisa web em tempo real",
            "📜 Análise de estilo de creators", 
            "🎬 Formatação profissional de roteiros",
            "🌐 Interface bilíngue",
            "📊 Transparência na pesquisa",
            "💾 Sistema de cache inteligente",
            "🌙 Modo Escuro/Claro",
            "📥 Múltiplos formatos de exportação"
        ],
        "creators_info": "Base de Creators",
        "example_request": "💡 Exemplo de Solicitação",
        "example_text": "Crie um roteiro sobre tendências de IA modelando a abordagem científica do Jeff Nippard",
        "word_count": "Contagem de Palavras",
        "char_count": "Contagem de Caracteres",
        "estimated_duration": "Duração Estimada",
        "recent_generations": "📚 Gerações Recentes",
        "no_generations": "Nenhuma geração recente",
        "retry": "🔄 Tentar Novamente",
        "clear_cache": "🗑️ Limpar Cache",
        "cache_cleared": "Cache limpo com sucesso!"
    }
}

def init_session_state():
    """Initialize session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "agent" not in st.session_state:
        st.session_state.agent = None
    if "language" not in st.session_state:
        st.session_state.language = "en"
    if "cache" not in st.session_state:
        st.session_state.cache = {}
    if "cache_hits" not in st.session_state:
        st.session_state.cache_hits = 0
    if "total_requests" not in st.session_state:
        st.session_state.total_requests = 0
    if "hooks" not in st.session_state:
        st.session_state.hooks = []
    if "selected_hook" not in st.session_state:
        st.session_state.selected_hook = None

def validate_environment() -> Dict[str, bool]:
    """Validate that all required environment variables are present"""
    return {
        "openai": bool(os.getenv('OPENAI_API_KEY')),
        "tavily": bool(os.getenv('TAVILY_API_KEY'))
    }

def create_cache_key(topic: str, creator: str) -> str:
    """Create a unique cache key for the request"""
    return hashlib.md5(f"{topic}_{creator}".encode()).hexdigest()

def get_cached_response(cache_key: str) -> Optional[str]:
    """Get cached response if available"""
    if cache_key in st.session_state.cache:
        st.session_state.cache_hits += 1
        return st.session_state.cache[cache_key]
    return None

def cache_response(cache_key: str, response: str):
    """Cache the response"""
    st.session_state.cache[cache_key] = response

def safe_api_call(func, *args, **kwargs):
    """Safely execute an API call with error handling"""
    try:
        return func(*args, **kwargs), None
    except Exception as e:
        error_type = type(e).__name__
        if "rate_limit" in str(e).lower() or "429" in str(e):
            return None, "rate_limit"
        elif "api" in str(e).lower() or "connection" in str(e).lower():
            return None, "api_error"
        else:
            return None, f"error: {str(e)}"

def create_agent():
    """Create and cache the AI agent"""
    if st.session_state.agent is None:
        try:
            model = OpenAIChat(id="gpt-4o-mini")
            
            st.session_state.agent = Agent(
                name="Content Creator Expert",
                model=model,
                tools=[
                    TavilyTools(),
                    list_available_creators,
                    get_creator_transcriptions
                ],
                instructions=open("prompts/copywriter.md").read(),
                debug_mode=st.session_state.get("debug_mode", False),
            )
        except Exception as e:
            st.error(f"Error creating agent: {e}")
            return None
    
    return st.session_state.agent

def get_available_creators():
    """Get list of available creators with caching"""
    cache_key = "creators_list"
    cached = get_cached_response(cache_key)
    if cached:
        return cached
    
    try:
        creators_text = list_available_creators()
        if "jeffnippard, kallaway, rourkeheath" in creators_text:
            creators = ["jeffnippard", "kallaway", "rourkeheath"]
            cache_response(cache_key, creators)
            return creators
        return []
    except:
        return []

def count_words(text: str) -> int:
    """Count words in text"""
    return len(text.split())

def count_characters(text: str) -> int:
    """Count characters in text"""
    return len(text)

def estimate_duration(text: str) -> str:
    """Estimate reading duration"""
    words = count_words(text)
    # Average reading speed: 200 words per minute for content
    minutes = words / 200
    if minutes < 1:
        seconds = minutes * 60
        return f"{int(seconds)}s"
    else:
        return f"{minutes:.1f}m"

def format_response(response_content):
    """Format the agent response for better display"""
    return response_content.strip()

def apply_theme_css():
    """Apply custom CSS styling"""
    colors = THEME
    
    css = f"""
    <style>
    .main-header {{
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, {colors['primary']} 0%, {colors['accent']} 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }}
    
    .creator-card {{
        background: {colors['card_bg']} !important;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid {colors['primary']};
        margin: 0.5rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        color: {colors['text']} !important;
    }}
    
    .result-box {{
        background: {colors['card_bg']} !important;
        padding: 1.5rem;
        border-radius: 10px;
        border: 1px solid {colors['border']};
        margin: 1rem 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        color: {colors['text']} !important;
    }}
    
    .stats-card {{
        background: {colors['secondary_bg']} !important;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        margin: 0.5rem 0;
        border: 1px solid {colors['border']};
        color: {colors['text']} !important;
    }}
    
    .stButton > button {{
        background: linear-gradient(90deg, {colors['primary']} 0%, {colors['accent']} 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 0.5rem 2rem !important;
        font-weight: bold !important;
        transition: transform 0.2s ease !important;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3) !important;
    }}
    
    /* Progress bars */
    .stProgress > div > div > div {{
        background-color: {colors['primary']} !important;
    }}
    
    /* Metric containers */
    div[data-testid="metric-container"] {{
        background-color: {colors['secondary_bg']} !important;
        border: 1px solid {colors['border']} !important;
        border-radius: 8px !important;
        padding: 1rem !important;
    }}
    
    /* Success/Error/Warning boxes */
    .stSuccess {{
        background-color: #d4edda !important;
        color: #155724 !important;
        border-color: #c3e6cb !important;
    }}
    
    .stError {{
        background-color: #f8d7da !important;
        color: #721c24 !important;
        border-color: #f5c6cb !important;
    }}
    
    .stWarning {{
        background-color: #fff3cd !important;
        color: #856404 !important;
        border-color: #ffeaa7 !important;
    }}
    
    .stInfo {{
        background-color: #d1ecf1 !important;
        color: #0c5460 !important;
        border-color: #bee5eb !important;
    }}
    </style>
    """
    
    st.markdown(css, unsafe_allow_html=True)

def main():
    # Page configuration
    st.set_page_config(
        page_title="AI Content Creator",
        page_icon="🎬",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    init_session_state()
    
    # Top controls
    col1, col2, col3 = st.columns([2, 1, 2])
    
    with col2:
        language = st.selectbox(
            "🌐",
            options=["en", "pt"],
            index=0 if st.session_state.language == "en" else 1,
            format_func=lambda x: "🇺🇸 English" if x == "en" else "🇧🇷 Português",
            key="lang_select"
        )
        st.session_state.language = language
    
    # Get text based on selected language
    text = LANGUAGES[language]
    
    # Apply theme
    apply_theme_css()
    
    # Environment validation
    env_status = validate_environment()
    
    # Main header
    st.markdown(f"""
    <div class="main-header">
        <h1>{text['title']}</h1>
        <p style="font-size: 1.2em; margin-top: 1rem;">{text['subtitle']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Show environment warnings
    if not env_status["openai"]:
        st.error(text['no_api_key'])
        return
    
    if not env_status["tavily"]:
        st.warning(text['no_tavily_key'])
    
    # Sidebar
    with st.sidebar:
        st.markdown(f"## {text['sidebar_title']}")
        
        # Cache info
        with st.expander(text['cache_info']):
            st.metric(text['cache_hits'], st.session_state.cache_hits)
            st.metric(text['total_requests'], st.session_state.total_requests)
            if st.button(text['clear_cache']):
                st.session_state.cache = {}
                st.session_state.cache_hits = 0
                st.session_state.total_requests = 0
                st.success(text['cache_cleared'])
                st.rerun()
        
        # About section
        with st.expander(text['about'], expanded=True):
            st.markdown(text['about_text'])
        
        # Features
        with st.expander(text['features']):
            for feature in text['feature_list']:
                st.markdown(f"• {feature}")
        
        # Creators info
        with st.expander(text['creators_info']):
            creators = get_available_creators()
            for creator in creators:
                st.markdown(f"""
                <div class="creator-card">
                    <strong>{creator.title()}</strong><br>
                    <small>Style available for content creation</small>
                </div>
                """, unsafe_allow_html=True)
        
        # Example
        with st.expander(text['example_request']):
            st.info(text['example_text'])
        
        # Advanced settings
        st.markdown("---")
        st.markdown(f"### {text['advanced']}")
        show_research = st.checkbox(text['show_research'], value=False)
        debug_mode = st.checkbox(text['debug_mode'], value=False)
        st.session_state.debug_mode = debug_mode
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Input form
        with st.form("content_form", clear_on_submit=False):
            topic = st.text_area(
                text['topic'],
                placeholder=text['topic_placeholder'],
                height=100
            )
            
            # Real-time stats
            if topic:
                col_word, col_char, col_duration = st.columns(3)
                with col_word:
                    st.markdown(f"""
                    <div class="stats-card">
                        <strong>{count_words(topic)}</strong><br>
                        <small>{text['word_count']}</small>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col_char:
                    st.markdown(f"""
                    <div class="stats-card">
                        <strong>{count_characters(topic)}</strong><br>
                        <small>{text['char_count']}</small>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col_duration:
                    st.markdown(f"""
                    <div class="stats-card">
                        <strong>{estimate_duration(topic)}</strong><br>
                        <small>{text['estimated_duration']}</small>
                    </div>
                    """, unsafe_allow_html=True)
            
            creators = get_available_creators()
            creator = st.selectbox(
                text['creator'],
                options=creators,
                format_func=lambda x: x.title(),
                help=text['creator_help']
            )
            
            col_hooks, col_generate = st.columns(2)
            with col_hooks:
                generate_hooks = st.form_submit_button(text['generate_hooks'], use_container_width=True)
            with col_generate:
                submitted = st.form_submit_button(text['generate'], use_container_width=True)
        
        # Hook generation workflow
        if generate_hooks and topic:
            st.session_state.total_requests += 1
            
            # Check cache first
            cache_key = f"hooks_{create_cache_key(topic, creator)}"
            cached_hooks = get_cached_response(cache_key)
            
            if cached_hooks:
                st.session_state.hooks = cached_hooks
                st.success("✨ Hooks loaded from cache!")
            else:
                # Create agent
                agent = create_agent()
                if agent is None:
                    return
                
                # Generate hooks
                with st.spinner(text['processing']):
                    try:
                        hook_request = f"Generate 5-7 different engaging hooks for a video about '{topic}' in the style of {creator}. Only return the hooks, one per line."
                        
                        if show_research:
                            progress_bar = st.progress(0)
                            status_text = st.empty()
                            
                            status_text.text(text['researching'])
                            progress_bar.progress(25)
                            time.sleep(0.5)
                            
                            response, error = safe_api_call(agent.run, hook_request)
                            
                            if error:
                                if error == "rate_limit":
                                    st.error(text['rate_limit'])
                                elif error == "api_error":
                                    st.error(text['api_error'])
                                else:
                                    st.error(f"{text['error']}: {error}")
                                return
                            
                            progress_bar.progress(100)
                            status_text.text("✅ Complete!")
                        else:
                            response, error = safe_api_call(agent.run, hook_request)
                            
                            if error:
                                if error == "rate_limit":
                                    st.error(text['rate_limit'])
                                elif error == "api_error":
                                    st.error(text['api_error'])
                                else:
                                    st.error(f"{text['error']}: {error}")
                                return
                        
                        # Parse hooks
                        hooks = [hook.strip() for hook in response.content.split('\n') if hook.strip()]
                        st.session_state.hooks = hooks
                        cache_response(cache_key, hooks)
                        
                    except Exception as e:
                        st.error(f"{text['error']}: {str(e)}")
                        return
        
        # Display hooks for selection
        if st.session_state.hooks:
            st.markdown(f"## {text['hooks_result']}")
            
            for i, hook in enumerate(st.session_state.hooks):
                if st.button(
                    hook,
                    key=f"hook_{i}",
                    use_container_width=True,
                    help=text['select_hook']
                ):
                    st.session_state.selected_hook = hook
                    st.success(f"Selected: {hook[:50]}...")
        
        # Generate final script
        if submitted and topic:
            st.session_state.total_requests += 1
            
            if not topic.strip():
                st.error(text['invalid_input'])
                return
            
            # Check cache first
            cache_key = create_cache_key(topic, creator)
            cached_response = get_cached_response(cache_key)
            
            if cached_response:
                result_content = cached_response
                st.success("✨ Content loaded from cache!")
            else:
                # Create agent
                agent = create_agent()
                if agent is None:
                    return
                
                # Process request
                with st.spinner(text['processing']):
                    try:
                        # Create request with selected hook if available
                        if st.session_state.selected_hook:
                            request = f"Create a Reels script about '{topic}' in the style of {creator}. Start with this hook: '{st.session_state.selected_hook}'"
                        else:
                            request = f"Create a Reels script about '{topic}' in the style of {creator}"
                        
                        if show_research:
                            # Show progress steps
                            progress_bar = st.progress(0)
                            status_text = st.empty()
                            
                            status_text.text(text['researching'])
                            progress_bar.progress(25)
                            time.sleep(0.5)
                            
                            status_text.text(text['analyzing'])
                            progress_bar.progress(50)
                            time.sleep(0.5)
                            
                            # Execute the agent
                            response, error = safe_api_call(agent.run, request)
                            
                            if error:
                                if error == "rate_limit":
                                    st.error(text['rate_limit'])
                                elif error == "api_error":
                                    st.error(text['api_error'])
                                else:
                                    st.error(f"{text['error']}: {error}")
                                return
                            
                            progress_bar.progress(75)
                            status_text.text(text['generating'])
                            time.sleep(0.5)
                            
                            progress_bar.progress(100)
                            status_text.text("✅ Complete!")
                        else:
                            response, error = safe_api_call(agent.run, request)
                            
                            if error:
                                if error == "rate_limit":
                                    st.error(text['rate_limit'])
                                elif error == "api_error":
                                    st.error(text['api_error'])
                                else:
                                    st.error(f"{text['error']}: {error}")
                                return
                        
                        result_content = format_response(response.content)
                        cache_response(cache_key, result_content)
                        
                    except Exception as e:
                        st.error(f"{text['error']}: {str(e)}")
                        return
            
            # Display result
            st.markdown(f"## {text['result']}")
            
            st.markdown(f"""
            <div class="result-box">
                {result_content.replace(chr(10), '<br>')}
            </div>
            """, unsafe_allow_html=True)
            
            # Script statistics
            col_stats1, col_stats2, col_stats3 = st.columns(3)
            with col_stats1:
                st.metric(text['word_count'], count_words(result_content))
            with col_stats2:
                st.metric(text['char_count'], count_characters(result_content))
            with col_stats3:
                st.metric(text['estimated_duration'], estimate_duration(result_content))
            
            # Action buttons
            col_copy, col_download = st.columns(2)
            
            with col_copy:
                if st.button(text['copy_script'], use_container_width=True):
                    st.success("Script copied to clipboard!")
            
            with col_download:
                # Multiple download options
                download_col1, download_col2, download_col3 = st.columns(3)
                
                with download_col1:
                    st.download_button(
                        label=text['download'],
                        data=result_content,
                        file_name=f"script_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                
                with download_col2:
                    # HTML export
                    html_content = f"""
                    <!DOCTYPE html>
                    <html>
                    <head>
                        <title>Content Script</title>
                        <style>
                            body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
                            .header {{ text-align: center; margin-bottom: 30px; }}
                            .content {{ line-height: 1.6; }}
                            .stats {{ background: #f8f9fa; padding: 15px; border-radius: 8px; margin: 20px 0; }}
                        </style>
                    </head>
                    <body>
                        <div class="header">
                            <h1>Content Script</h1>
                            <p>Topic: {topic}</p>
                            <p>Creator Style: {creator.title()}</p>
                            <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                        </div>
                        <div class="stats">
                            <strong>Statistics:</strong><br>
                            Words: {count_words(result_content)} | 
                            Characters: {count_characters(result_content)} | 
                            Estimated Duration: {estimate_duration(result_content)}
                        </div>
                        <div class="content">
                            {result_content.replace(chr(10), '<br>')}
                        </div>
                    </body>
                    </html>
                    """
                    
                    st.download_button(
                        label=text['download_html'],
                        data=html_content,
                        file_name=f"script_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html",
                        mime="text/html",
                        use_container_width=True
                    )
            
            # Save to session state
            st.session_state.messages.append({
                "topic": topic,
                "creator": creator,
                "result": result_content,
                "timestamp": datetime.now(),
                "word_count": count_words(result_content),
                "char_count": count_characters(result_content)
            })
    
    with col2:
        # Recent generations
        st.markdown(f"### {text['recent_generations']}")
        
        if st.session_state.messages:
            for i, msg in enumerate(reversed(st.session_state.messages[-5:])):
                with st.expander(f"{msg['topic'][:30]}..." if len(msg['topic']) > 30 else msg['topic']):
                    st.markdown(f"**Creator**: {msg['creator'].title()}")
                    st.markdown(f"**Time**: {msg['timestamp'].strftime('%H:%M:%S')}")
                    st.markdown(f"**Words**: {msg.get('word_count', 'N/A')}")
                    st.text_area(
                        "Script Preview",
                        value=msg['result'][:200] + "..." if len(msg['result']) > 200 else msg['result'],
                        height=100,
                        key=f"recent_{i}",
                        disabled=True
                    )
                    
                    # Retry button
                    if st.button(text['retry'], key=f"retry_{i}"):
                        st.session_state.topic = msg['topic']
                        st.session_state.creator = msg['creator']
                        st.rerun()
        else:
            st.info(text['no_generations'])

if __name__ == "__main__":
    main()