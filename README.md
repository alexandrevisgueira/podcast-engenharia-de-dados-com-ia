# 🎙️ Podcast: Engenharia de Dados com IA

Projeto desenvolvido durante o desafio da DIO, usando IA Generativa para criar um
episódio de podcast completo (roteiro, narração e capa).

## Tema
Como a Engenharia de Dados impulsiona a Inteligência Artificial.

## Ferramentas utilizadas
- Claude (Anthropic) — geração do roteiro
- gTTS / ElevenLabs — narração (Text-to-Speech, com failover automático)
- Gerador de imagens por IA — capa
- Python — automação do pipeline de áudio
- GitHub — versionamento e portfólio

## Estrutura
podcast-engenharia-de-dados-com-ia/
│
├── README.md
├── prompts.md
├── roteiro.md
│
├── audio/
│     podcast.mp3
│
├── imagens/
│     capa.png
│
└── LICENSE

## Como o áudio foi gerado
O arquivo `audio/podcast.mp3` foi gerado automaticamente a partir de `roteiro.md`
usando um script Python com failover: tenta primeiro a API da ElevenLabs (voz mais
natural) e, caso indisponível, usa o Google TTS (gTTS) como contingência.

## Objetivo
Demonstrar, na prática, a utilização de IAs Generativas em um pipeline de criação de
conteúdo (texto → áudio → publicação), conectando o projeto ao restante do portfólio
em Engenharia de Dados.