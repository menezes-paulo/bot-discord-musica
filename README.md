# Bot de Música para Discord em Python

Bot de música para o Discord que busca e reproduz áudios do YouTube diretamente em canais de voz.

## Funcionalidades
- Reprodução de áudio do YouTube via busca por texto
- Conexão e desconexão automática de canais de voz
- Comandos interativos de áudio e utilitários
- Menu de ajuda com lista de comandos

## Como executar

1. Clone o repositório:
git clone https://github.com/menezes-paulo/bot-discord-musica.git

2. Instale as dependências:
pip install discord.py yt-dlp

3. Certifique-se de ter o FFmpeg instalado no seu sistema.

4. Adicione seu token no script e rode o bot:
python main.py

## Comandos Principais
- `b!ajuda`: Exibe a lista de comandos
- `b!play <busca>`: Busca e toca uma música
- `b!stop`: Para a música e desconecta do canal
- `b!join` / `b!leave`: Conecta/desconecta do canal de voz