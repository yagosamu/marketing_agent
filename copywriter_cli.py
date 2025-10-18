from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.tavily import TavilyTools

from transcription_reader import get_creator_transcriptions, list_available_creators
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    """Executa o agente copywriter de forma interativa"""
    
    # Verificar se as chaves de API estão configuradas
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ OPENAI_API_KEY não encontrada no arquivo .env")
        return
    
    if not os.getenv('TAVILY_API_KEY'):
        print("❌ TAVILY_API_KEY não encontrada no arquivo .env")
        return
    
    print("🚀 Inicializando Agente Copywriter...")
    
    model = OpenAIChat(id="gpt-4o-mini")
    
    copywriter = Agent(
        name="Copywriter Expert",
        model=model,
        tools=[
            TavilyTools(),
            list_available_creators,
            get_creator_transcriptions
        ],
        instructions=open("prompts/copywriter.md").read(),
        debug_mode=True,
    )
    
    print("✅ Agente carregado com sucesso!")
    print("📝 Ferramentas disponíveis:")
    print("   - 🔍 Pesquisa web (Tavily)")
    print("   - 📁 Lista de creators disponíveis") 
    print("   - 📜 Acesso a transcrições dos creators")
    print("   - 🎬 Criação de roteiros personalizados")
    print("\n" + "="*50)
    
    # Loop interativo
    while True:
        try:
            user_input = input("\n💬 Digite sua solicitação (ou 'quit' para sair): ")
            
            if user_input.lower() in ['quit', 'exit', 'sair']:
                print("👋 Até logo!")
                break
            
            if not user_input.strip():
                continue
                
            print("\n🤖 Processando...")
            response = copywriter.run(user_input)
            print(f"\n📋 Resposta:\n{response.content}")
            
        except KeyboardInterrupt:
            print("\n👋 Até logo!")
            break
        except Exception as e:
            print(f"\n❌ Erro: {e}")

if __name__ == "__main__":
    main()