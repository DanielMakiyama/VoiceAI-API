import os
import time
import sounddevice as sd
from scipy.io.wavfile import write
import whisper
from groq import Groq
from gtts import gTTS
import pygame  # Usando pygame ao invés de playsound para evitar travamento de arquivos

# Constantes de Configuração
TAXA_AMOSTRAGEM = 44100
DURACAO_SEGUNDOS = 5
ARQUIVO_AUDIO_TEMP = "fala_usuario_temp.wav"
MODELO_WHISPER = "small"
MODELO_LLM = "llama-3.1-8b-instant"
PROMPT_SISTEMA = "Você é um assistente de voz prestativo. Responda de forma clara e concisa em português."

class AssistenteVoz:
    def __init__(self):
        # 1. Segurança: Pegando a chave do ambiente
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            raise ValueError("Chave de API não encontrada. Defina a variável de ambiente GROQ_API_KEY.")
        
        self.cliente_groq = Groq(api_key=api_key)
        self.historico_conversa = []
        
        # Inicializa o mixer de áudio para evitar bugs do playsound
        pygame.mixer.init() 

        print("Carregando modelo Whisper (isso pode levar alguns segundos)...")
        self.modelo_whisper = whisper.load_model(MODELO_WHISPER)
        print("Assistente pronto e carregado!\n")

    def gravar_audio(self):
        print("Gravando... Fale agora!")
        try:
            gravacao = sd.rec(
                int(DURACAO_SEGUNDOS * TAXA_AMOSTRAGEM),
                samplerate=TAXA_AMOSTRAGEM,
                channels=1
            )
            sd.wait()
            write(ARQUIVO_AUDIO_TEMP, TAXA_AMOSTRAGEM, gravacao)
            print("Gravação concluída.")
            return True
        except Exception as e:
            print(f"Erro ao gravar áudio: {e}")
            return False

    def transcrever_audio(self):
        try:
            resultado = self.modelo_whisper.transcribe(ARQUIVO_AUDIO_TEMP, fp16=False)
            return resultado["text"].strip()
        except Exception as e:
            print(f"Erro na transcrição: {e}")
            return ""

    def obter_resposta_groq(self, texto_usuario):
        self.historico_conversa.append({"role": "user", "content": texto_usuario})
        
        try:
            resposta = self.cliente_groq.chat.completions.create(
                model=MODELO_LLM,
                messages=[
                    {"role": "system", "content": PROMPT_SISTEMA},
                    *self.historico_conversa
                ]
            )
            texto_resposta = resposta.choices[0].message.content
            self.historico_conversa.append({"role": "assistant", "content": texto_resposta})
            return texto_resposta
        except Exception as e:
            print(f"Erro ao comunicar com a LLM: {e}")
            # Remove a última mensagem para não corromper o histórico em caso de erro
            self.historico_conversa.pop() 
            return "Desculpe, tive um problema ao processar sua resposta."

    def falar_resposta(self, texto):
        arquivo_temp = f"resposta_temp_{int(time.time())}.mp3"
        try:
            # Gera e salva o áudio
            voz = gTTS(text=texto, lang='pt', slow=False)
            voz.save(arquivo_temp)
            
            # Reproduz com pygame
            pygame.mixer.music.load(arquivo_temp)
            pygame.mixer.music.play()
            
            # Espera a música terminar de tocar
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)
                
        except Exception as e:
            print(f"Erro ao sintetizar voz: {e}")
        finally:
            # Limpeza de recursos: Garante que o arquivo será deletado
            pygame.mixer.music.unload()
            if os.path.exists(arquivo_temp):
                try:
                    os.remove(arquivo_temp)
                except OSError as e:
                    print(f"Aviso: Não foi possível deletar o arquivo temporário {arquivo_temp}: {e}")

    def iniciar(self):
        print("Pressione Ctrl+C para encerrar.\n")
        while True:
            try:
                input("Pressione ENTER para começar a gravar...")
                
                if not self.gravar_audio():
                    continue

                print("Transcrevendo...")
                texto = self.transcrever_audio()

                if not texto:
                    print("Nenhuma fala detectada. Tente novamente.\n")
                    continue

                print(f"Você disse: {texto}")

                if "sair" in texto.lower():
                    print("Encerrando assistente. Até logo!")
                    break

                print("Obtendo resposta...")
                resposta = self.obter_resposta_groq(texto)
                print(f"Assistente: {resposta}\n")

                self.falar_resposta(resposta)

            except KeyboardInterrupt:
                print("\nAssistente encerrado pelo usuário.")
                break
            except Exception as e:
                print(f"Erro inesperado: {e}")

# Ponto de entrada do script
if __name__ == "__main__":
    app = AssistenteVoz()
    app.iniciar()