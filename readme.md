# 🔤 Jogo da Forca (Hangman Game)

Um jogo da forca clássico, simples e interativo, desenvolvido em **Python**. O objetivo é adivinhar a palavra secreta escolhida aleatoriamente pelo sistema, chutando uma letra de cada vez.

## 🚀 Funcionalidades

- **Seleção Aleatória:** O jogo escolhe uma palavra aleatória de uma lista externa.
- **Validação de Entrada:**
  - Impede a entrada de mais de uma letra por vez.
  - Impede entradas vazias.
  - Avisa se a letra já foi tentada anteriormente.
  - Normaliza entradas (converte maiúsculas para minúsculas).
- **Interface Limpa:** O terminal é limpo a cada rodada para manter a visualização organizada.
- **Sistema de Replay:** Permite jogar novamente sem precisar reiniciar o script.
- **Feedback Visual:** Mostra quais letras foram acertadas e a lista de erros.

## 📋 Pré-requisitos

Para rodar este projeto, você precisa ter o **Python 3.x** instalado em sua máquina.

## 🔧 Instalação e Configuração

1. **Clone o repositório** ou baixe o arquivo do código principal.

2. **Crie o arquivo de palavras:**
   O código importa uma lista de um arquivo externo. Crie um arquivo chamado `palavras.py` na mesma pasta do script principal com o seguinte conteúdo:

   ```python
   # palavras.py
   lista_palavras = [
       "python",
       "desenvolvimento",
       "tecnologia",
       "logica",
       "computador"
   ]

Gemini said
Aqui está o código fonte do README.md. Você pode clicar no botão de copiar no canto da caixa e colar direto no seu arquivo.

Markdown
# 🔤 Jogo da Forca (Hangman Game)

Um jogo da forca clássico, simples e interativo, desenvolvido em **Python**. O objetivo é adivinhar a palavra secreta escolhida aleatoriamente pelo sistema, chutando uma letra de cada vez.

## 🚀 Funcionalidades

- **Seleção Aleatória:** O jogo escolhe uma palavra aleatória de uma lista externa.
- **Validação de Entrada:**
  - Impede a entrada de mais de uma letra por vez.
  - Impede entradas vazias.
  - Avisa se a letra já foi tentada anteriormente.
  - Normaliza entradas (converte maiúsculas para minúsculas).
- **Interface Limpa:** O terminal é limpo a cada rodada para manter a visualização organizada.
- **Sistema de Replay:** Permite jogar novamente sem precisar reiniciar o script.
- **Feedback Visual:** Mostra quais letras foram acertadas e a lista de erros.

## 📋 Pré-requisitos

Para rodar este projeto, você precisa ter o **Python 3.x** instalado em sua máquina.

## 🔧 Instalação e Configuração

1. **Clone o repositório** ou baixe o arquivo do código principal.

2. **Crie o arquivo de palavras:**
   O código importa uma lista de um arquivo externo. Crie um arquivo chamado `palavras.py` na mesma pasta do script principal com o seguinte conteúdo:

   ```python
   # palavras.py
   lista_palavras = [
       "python",
       "desenvolvimento",
       "tecnologia",
       "logica",
       "computador"
   ]
## ▶️ Como Executar
Abra o seu terminal na pasta do projeto e execute o comando abaixo (substitua pelo nome que você salvou o script principal):

Bash
python jogo_forca.py

## ⚠️ Compatibilidade de Sistema (Windows vs Linux/Mac)
O código utiliza o comando os.system("cls") para limpar a tela, que funciona nativamente no Windows.

Se você estiver utilizando Linux ou macOS, deve alterar as linhas que contêm os.system("cls") para: os.system("clear")