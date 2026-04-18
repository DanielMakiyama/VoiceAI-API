# 🎙️ VoiceAI — Assistente de Voz com Inteligência Artificial

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python&logoColor=white)
![Whisper](https://img.shields.io/badge/OpenAI-Whisper-412991?style=for-the-badge&logo=openai&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.1-orange?style=for-the-badge)
![gTTS](https://img.shields.io/badge/Google-gTTS-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge)

## Sobre o Projeto

VoiceAI é um assistente de voz inteligente desenvolvido como desafio do curso na DIO. O projeto integra gravação de áudio, reconhecimento de fala, processamento por IA e síntese de voz, criando um pipeline completo de comunicação por voz.

O usuário fala, o assistente entende, pensa e responde — tudo em português.

---

## ⚙️ Como Funciona

```
Microfone → Whisper (transcrição) → Groq/LLaMA (resposta) → gTTS (voz) → Alto-falante
```

1. **Gravação**: captura o áudio do microfone via `sounddevice`
2. **Transcrição**: converte fala em texto com o modelo Whisper
3. **Resposta**: envia o texto para o modelo LLaMA 3.1 via API do Groq
4. **Síntese**: converte a resposta em áudio com Google Text-to-Speech
5. **Reprodução**: toca a resposta em voz alta

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Função |
|---|---|
| [OpenAI Whisper](https://github.com/openai/whisper) | Reconhecimento de fala (Speech-to-Text) |
| [Groq API](https://console.groq.com) | Modelo de linguagem LLaMA 3.1 (gratuito) |
| [gTTS](https://gtts.readthedocs.io) | Síntese de voz (Text-to-Speech) |
| [sounddevice](https://python-sounddevice.readthedocs.io) | Gravação de áudio pelo microfone |
| [scipy](https://scipy.org) | Salvamento do arquivo de áudio WAV |
| [playsound](https://github.com/TaylorSMarks/playsound) | Reprodução do áudio de resposta |
| [ffmpeg](https://ffmpeg.org) | Processamento de áudio (dependência do Whisper) |

---

## Como Instalar e Executar

### Pré-requisitos

- Python 3.10 ou superior
- [ffmpeg](https://ffmpeg.org/download.html) instalado e configurado no PATH
- Chave de API gratuita do [Groq](https://console.groq.com)

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/voiceai.git
cd voiceai
```

### 2. Instale as dependências

```bash
pip install sounddevice scipy openai-whisper groq gtts playsound google-genai
```

### 3. Configure a chave da API

**Windows:**
```bash
set GROQ_API_KEY=sua-chave-aqui
```

**Mac/Linux:**
```bash
export GROQ_API_KEY=sua-chave-aqui
```

> Ou cole diretamente no código na variável `api_key`.

### 4. Execute

```bash
python main.py
```

---

## Como Usar

1. Rode o script e aguarde o modelo Whisper carregar
2. Pressione **ENTER** para iniciar a gravação
3. Fale por até 5 segundos
4. Aguarde a transcrição e a resposta da IA
5. Ouça a resposta em voz alta
6. Repita quantas vezes quiser
7. Fale **"sair"** ou pressione **Ctrl+C** para encerrar

---

## 📁 Estrutura do Projeto

```
voiceai/
├── main.py           # Código principal
├── minha_fala.wav    # Áudio gravado (gerado automaticamente)
├── resposta_ia.mp3   # Resposta em áudio (gerado automaticamente)
└── README.md
```

---

## Próximas Melhorias

### Segurança
- **Remover chave do código-fonte**: substituir a chave de API hardcoded pelo uso de variáveis de ambiente com a biblioteca `python-dotenv`, evitando vazamento de credenciais ao subir o código no GitHub
- **Adicionar `.gitignore`**: ignorar arquivos `.env`, `.wav` e `.mp3` para que não sejam versionados acidentalmente

### Bugs e Gerenciamento de Recursos
- **Vazamento de arquivos `.mp3`**: a função `falar_resposta()` gera um arquivo de áudio novo a cada resposta sem deletá-los, enchendo o disco com o tempo adicionar `os.remove()` após a reprodução
- **Bloqueio de arquivo no Windows**: a biblioteca `playsound` tem um bug conhecido que trava o arquivo após reprodução avaliar substituição por `pygame` para gerenciamento mais robusto do áudio

### Engenharia de Software
- **Tratamento de erros nas chamadas de rede**: adicionar blocos `try/except` nas chamadas à API do Groq e ao gTTS para evitar que o programa quebre quando a internet falhar
- **Encapsulamento com Orientação a Objetos**: mover variáveis globais como `historico_conversa`, `modelo_whisper` e `client` para dentro de uma classe, facilitando manutenção e escalabilidade
- **Centralizar configurações**: mover o prompt do sistema, o modelo do Whisper e o modelo do Groq para constantes no topo do arquivo ou para um arquivo de configuração separado

---

## 📚 Desenvolvido durante

Curso de Inteligência Artificial — [DIO](https://www.dio.me)
