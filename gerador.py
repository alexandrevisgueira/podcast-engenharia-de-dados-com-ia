import os
from gtts import gTTS
from dotenv import load_dotenv

load_dotenv()

def gerar_audio(texto_roteiro: str, nome_arquivo: str) -> None:
    """Gera áudio com failover: tenta ElevenLabs, cai para gTTS se falhar."""
    if not texto_roteiro or not texto_roteiro.strip():
        raise ValueError("O roteiro está vazio.")

    api_key = os.getenv("ELEVENLABS_API_KEY")

    if api_key:
        try:
            _gerar_via_elevenlabs(texto_roteiro, nome_arquivo, api_key)
            print(f"✅ Áudio gerado via ElevenLabs: {nome_arquivo}")
            return
        except Exception as erro:
            print(f"⚠️ ElevenLabs falhou ({erro}). Usando gTTS como contingência.")

    _gerar_via_gtts(texto_roteiro, nome_arquivo)
    print(f"✅ Áudio gerado via gTTS (contingência): {nome_arquivo}")


def _gerar_via_elevenlabs(texto: str, nome_arquivo: str, api_key: str) -> None:
    import requests

    voice_id = os.getenv("ELEVENLABS_VOICE_ID", "21m00Tcm4TlvDq8ikWAM")
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json"
    }
    payload = {
        "text": texto,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
    }

    response = requests.post(url, json=payload, headers=headers, timeout=30)
    response.raise_for_status()

    with open(nome_arquivo, "wb") as f:
        f.write(response.content)


def _gerar_via_gtts(texto: str, nome_arquivo: str) -> None:
    motor_tts = gTTS(text=texto, lang='pt', slow=False)
    motor_tts.save(nome_arquivo)


def carregar_texto_do_roteiro(caminho: str) -> str:
    """Lê o roteiro.md e remove os títulos (#) pra narração ficar limpa."""
    with open(caminho, "r", encoding="utf-8") as f:
        linhas = f.readlines()
    texto_limpo = " ".join(
        linha.strip() for linha in linhas if not linha.strip().startswith("#")
    )
    return texto_limpo


if __name__ == "__main__":
    roteiro = carregar_texto_do_roteiro("roteiro.md")
    gerar_audio(roteiro, "audio/podcast.mp3")