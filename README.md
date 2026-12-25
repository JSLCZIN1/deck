# Jonas Deck

Transforme o celular (ou outro computador) em um painel de botões para controlar um PC com Windows pelo navegador: música, volume, programas, sites e atalhos.

## O que ele faz

- Controla a mídia: tocar/pausar, anterior, próxima, volume e mudo
- Abre programas e sites
- Executa atalhos, como capturar a tela ou mostrar a área de trabalho
- Bloqueia o PC
- Mostra o uso de CPU e RAM, atualizado a cada poucos segundos
- Protege o acesso com um PIN

## Requisitos

- Windows
- [Python](https://www.python.org/downloads/) 3.9 ou mais novo

Não precisa instalar nenhuma biblioteca.

## Como usar

1. Baixe o projeto (**Code > Download ZIP** no GitHub) ou clone:

   ```bash
   git clone https://github.com/JSLCZIN1/deck.git
   cd deck
   ```

2. Inicie o programa:

   ```bash
   python deck.py
   ```

3. O terminal mostra os endereços e o PIN:

   ```
   No PC:           http://localhost:5000
   No celular/note: http://192.168.0.10:5000
   PIN: 123456
   ```

   O IP e o PIN acima são exemplos. Use os que aparecerem para você.

4. No celular, conectado à **mesma rede** do PC, abra o endereço no navegador e digite o PIN.

5. Para encerrar, aperte `Ctrl+C` no terminal ou feche a janela.

## Como personalizar os botões

Edite o arquivo `botoes.json`, salve e recarregue a página. Não precisa reiniciar o programa.

Cada botão tem um `nome` e **uma** das três opções abaixo.

| Opção | Para que serve | Exemplo |
|---|---|---|
| `teclas` | Apertar uma tecla ou combinação | `{"nome": "Copiar", "teclas": ["ctrl", "c"]}` |
| `abrir` | Abrir programa, site ou link de aplicativo | `{"nome": "Spotify", "abrir": "spotify:"}` |
| `acao` | Ação especial (só existe `bloquear`) | `{"nome": "Bloquear PC", "acao": "bloquear"}` |

Separe os botões com vírgula, sem vírgula depois do último.

### Teclas disponíveis

- Modificadoras: `ctrl`, `shift`, `alt`, `win`
- Outras: `esc`, `tab`, `enter`, `espaco`, `f4`, `f5`, `f11`, `printscreen`
- Mídia: `tocar`, `proxima`, `anterior`, `mudo`, `vol+`, `vol-`
- Letras e números: `"a"`, `"d"`, `"1"` etc.

## Arquivos

| Arquivo | Função |
|---|---|
| `deck.py` | Servidor que roda no PC e executa os comandos |
| `index.html` | Página com os botões |
| `botoes.json` | Lista dos botões |

## Segurança

- Use somente em uma rede de confiança, como a de casa. A conexão é HTTP, **sem criptografia**.
- Não exponha a porta 5000 para a internet.
- Um novo PIN é gerado cada vez que o programa inicia.
- Após 10 PINs errados, o aparelho fica bloqueado até o programa ser reiniciado.

## Problemas comuns

**O celular não abre a página.** Confira se os dois estão na mesma rede. Se o Firewall do Windows perguntar, permita o Python em redes **privadas**.

**PIN incorreto.** Recarregue a página e digite o PIN que está no terminal agora.

**Um botão não abre o programa.** O Windows nem sempre encontra o programa só pelo nome. Coloque o caminho completo, com barras duplas: `"C:\\Pasta\\programa.exe"`.

**`python` não é reconhecido.** Tente `py deck.py` ou reinstale o Python marcando **Add Python to PATH**.
