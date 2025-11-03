# Space Game 2D com Login

Um jogo 2D de nave espacial desenvolvido em Python, utilizando Pygame para gráficos e Tkinter para interface de login. O projeto inclui funcionalidades de CRUD (Create, Read, Update, Delete) para gerenciamento de usuários e pontuações, armazenados em um banco de dados MySQL.

## Descrição

Este é um jogo simples onde o jogador controla uma nave, atira em inimigos e acumula pontos baseados no tempo de sobrevivência. O foco está na modularização do código, boas práticas de desenvolvimento e integração com banco de dados. Ideal para portfólio, demonstrando habilidades em Python, Pygame, Tkinter, MySQL e versionamento com Git.

## Funcionalidades

- **Login e Cadastro:** Interface Tkinter para autenticação de usuários.
- **Jogo:** Controle de nave com teclado, tiros automáticos, colisões e barra de vida.
- **Pontuação:** Sistema de high score persistente no banco de dados.
- **Áudio:** Música de fundo e efeitos sonoros.
- **Modularização:** Código organizado em módulos (`sprites.py`, `database.py`, `menu.py`, `settings.py`).

## Requisitos

- **Python 3.11** (versões superiores não são compatíveis com Pygame).
- **MySQL Server** (para banco de dados).
- **Bibliotecas:** Pygame, Tkinter (incluído no Python), mysql-connector-python, python-dotenv.

## Instalação e Configuração

### **Clone o repositório:**

```bash
git clone https://github.com/username/space-game-2d
```

---

### **Instale o Python 3.11** (se não tiver)

- Baixe do site oficial: <https://www.python.org/downloads/>

---

### **Crie e ative o ambiente virtual:**

```bash
python -m venv venv
venv\Scripts\activate
```

### **Instale as dependências:**

```bash
pip install pygame
pip install tk
pip install mysql-connector-python
pip install python-dotenv
```

### **Configure o banco de dados:**

- Instale e inicie o MySQL Server.
- Execute o script `sa.sql` para criar o banco e tabelas:

  ```bash
  mysql -u root -p < [sa.sql](http://_vscodecontentref_/3)
  ```

- Crie um arquivo `.env` na raiz do projeto com:

  ```env
  DATABASE_PASSWORD=sua_senha_mysql
  ```

### **Execute o jogo:**

```bash
python main.py
```

## Notas

- O jogo é um projeto de aprendizado e pode ser expandido com funcionalidades como mapas, gráficos de pontuação, efeitos visuais e mais inimigos.
- O código está estruturado para ser fácil de entender e modificar.
- O uso de Tkinter para login é uma escolha para demonstrar a interface gráfica, mas pode ser substituído por outras ferramentas.

## Tecnologias Utilizadas

- **Python 3.11:** Linguagem principal.
- **Pygame:** Gráficos, áudio e eventos do jogo.
- **Tkinter:** Interface gráfica para menu.
- **MySQL:** Banco de dados para usuários e pontuações.
- **python-dotenv:** Carregamento de variáveis de ambiente.
- **Git:** Versionamento de código.

## Habilidades Demonstradas

- **Engenharia de Software:** Refatoração de código monolítico para modular, separação de responsabilidades.
- **Desenvolvimento de Jogos:** Lógica de sprites, colisões, eventos e loop de jogo.
- **Integração de Banco de Dados:** CRUD com MySQL, tratamento de conexões.
- **Versionamento:** Commits frequentes, resolução de conflitos.
- **Resolução de Problemas:** Debugging de erros, compatibilidade de versões.

## Contribuição

Sinta-se à vontade para abrir issues ou pull requests. Para sugestões, entre em contato.

## Licença

Este projeto é de uso educacional. Não há licença específica.

---

**Autor:** MarcoosChina  
**Repositório:** [GitHub](https://github.com/MarcoosChina/Space-Game-2D-Com-Login)
