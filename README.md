# 🎯 Análise de Estatísticas - Understat

Aplicação web para análise de estatísticas de jogadores e times do Understat, extraindo dados de chutes, gols e xG.

## 🚀 Funcionalidades

### 👤 Análise de Jogadores
- Extrai dados das últimas N partidas de qualquer jogador
- Mostra chutes, gols e xG por partida
- Calcula médias e estatísticas gerais

### 🏟️ Análise de Times
- Lista todos os jogadores do time ordenados por chutes
- Mostra estatísticas individuais de cada jogador
- Calcula totais e médias do time

## 🐳 Execução com Docker

### Docker Compose (Recomendado)

```bash
# Construir e executar
docker-compose up --build

# Executar em background
docker-compose up -d --build

# Parar os containers
docker-compose down
```

### Docker apenas

```bash
# Construir a imagem
docker build -t understat-analyzer .

# Executar o container
docker run -p 7860:7860 understat-analyzer
```

## 🌐 Acesso

- **Aplicação:** http://localhost:7860

## 📋 Exemplos de URLs

### Jogadores
- **Raphinha:** https://understat.com/player/8026
- **Vini Jr:** https://understat.com/player/12294
- **Haaland:** https://understat.com/player/4180
- **Mbappé:** https://understat.com/player/3187

### Times
- **Real Madrid:** https://understat.com/team/Real_Madrid/2023
- **Barcelona:** https://understat.com/team/Barcelona/2023
- **Man City:** https://understat.com/team/Manchester_City/2023
- **PSG:** https://understat.com/team/Paris_Saint_Germain/2023

## 💻 Execução Local (Sem Docker)

```bash
# Instalar dependências
pip install -r requirements.txt

# Executar aplicação
python app.py
```

## 📁 Estrutura do Projeto

```
├── app.py                 # Interface Gradio principal
├── requirements.txt       # Dependências Python
├── Dockerfile            # Configuração Docker
├── docker-compose.yml    # Orquestração Docker
├── .dockerignore        # Arquivos ignorados pelo Docker
└── README.md            # Documentação
```

## 🔧 Tecnologias

- **Python 3.10**
- **Gradio** - Interface web
- **Requests** - Requisições HTTP
- **BeautifulSoup** - Parseamento HTML
- **Docker** - Containerização

## 📊 Dados Extraídos

### Para Jogadores
- Chutes por partida
- Gols marcados
- Expected Goals (xG)
- Médias por partida

### Para Times
- Ranking de jogadores por chutes
- Estatísticas individuais
- Totais do time
- Médias por jogador

## 🛠️ Desenvolvimento

```bash
# Clonar repositório
git clone <repository-url>
cd bet-agent

# Executar com Docker
docker-compose up --build

# Ou executar localmente
pip install -r requirements.txt
python app.py
```

## 📝 Licença

Este projeto é para fins educacionais e de análise de dados esportivos.
