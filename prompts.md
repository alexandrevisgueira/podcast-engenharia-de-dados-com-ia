# Prompts Utilizados

## Roteiro
Você é um roteirista profissional de podcasts de tecnologia.
Crie um roteiro para um episódio de aproximadamente 5 minutos.
Tema:
"Como a Engenharia de Dados impulsiona a Inteligência Artificial"
O roteiro deve ser dividido em:

Introdução chamativa
Explicação simples
Exemplo prático
Curiosidade
Encerramento

O tom deve ser descontraído, didático e voltado para iniciantes.
Gerado com Claude (Anthropic).

---

## Capa
Modern podcast cover about Data Engineering and Artificial Intelligence.
Dark background with blue and purple neon lights.
Include:

database icon
cloud computing
artificial intelligence
data pipelines
futuristic style
professional podcast cover

Title: DataCast IA
Subtitle: Engenharia de Dados e Inteligência Artificial
Ultra realistic
High quality
---

## Narração
Áudio gerado via script Python (`gerador.py`) com Google Text-to-Speech (gTTS),
lendo o conteúdo de `roteiro.md` em português, com fallback para ElevenLabs quando
a chave de API está disponível.
