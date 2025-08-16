import gradio as gr
import json
import re
import requests
import statistics
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
from bs4 import BeautifulSoup

def get_player_html(player_url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(player_url, headers=headers)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"❌ Erro ao pegar HTML: {e}"

def get_team_html(team_url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(team_url, headers=headers)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"❌ Erro ao pegar HTML: {e}"

def extract_shot_data(html_content, num_matches=5):
    if not html_content or html_content.startswith("❌"):
        return "❌ Não foi possível obter dados do jogador"
    
    # Extract player name from HTML
    player_name = "Jogador"
    soup = BeautifulSoup(html_content, 'html.parser')
    title_tag = soup.find('title')
    if title_tag:
        title_text = title_tag.get_text()
        player_name = title_text.split(" | ")[0]
    
    matches_match = re.search(r'var matchesData\s*=\s*JSON\.parse\(\'([^\']+)\'\)', html_content)
    
    if not matches_match:
        return "❌ Não foi possível extrair matchesData do HTML"
    
    try:
        matches_json_str = matches_match.group(1)
        matches_json_str = matches_json_str.encode('utf-8').decode('unicode_escape')
        matches_data = json.loads(matches_json_str)
        
        if len(matches_data) == 0:
            return "❌ Nenhuma partida encontrada para este jogador"
        
        last_n_matches = list(reversed(matches_data))[-num_matches:]
        
        result = f"🎯 CHUTES NAS ÚLTIMAS {num_matches} PARTIDAS\n"
        result += "=" * 50 + "\n\n"
        result += f"👤 Jogador: {player_name}\n"
        result += f"📊 Total de partidas disponíveis: {len(matches_data)}\n"
        result += f"📊 Mostrando as últimas {num_matches} partidas:\n\n"
        
        total_shots = 0
        total_goals = 0
        total_xg = 0.0
        
        for i, match in enumerate(last_n_matches, 1):
            date = match.get('date', 'N/A')
            shots = int(match.get('shots', 0))
            goals = int(match.get('goals', 0))
            xg = float(match.get('xG', 0))
            team = match.get('a_team', 'N/A')
            opponent = match.get('h_team', 'N/A')
            
            total_shots += shots
            total_goals += goals
            total_xg += xg
            
            result += f"Partida {i}:\n"
            result += f"  • Data: {date}\n"
            result += f"  • {team} vs {opponent}\n"
            result += f"  • Chutes: {shots}\n"
            result += f"  • Gols: {goals}\n"
            result += f"  • xG: {xg:.2f}\n\n"
        
        # Calculate standard deviation for shots
        shots_list = [int(match.get('shots', 0)) for match in last_n_matches]
        shots_std = statistics.stdev(shots_list) if len(shots_list) > 1 else 0
        
        result += f"📈 ESTATÍSTICAS DAS ÚLTIMAS {num_matches} PARTIDAS:\n"
        result += "-" * 40 + "\n"
        result += f"Total de chutes: {total_shots}\n"
        result += f"Total de gols: {total_goals}\n"
        result += f"Total xG: {total_xg:.2f}\n"
        result += f"Média de chutes por partida: {total_shots/num_matches:.1f}\n"
        result += f"Desvio padrão de chutes: {shots_std:.1f}\n"
        result += f"Média de gols por partida: {total_goals/num_matches:.2f}\n"
        result += f"Média xG por partida: {total_xg/num_matches:.2f}\n"
        
        # Create visualization
        try:
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
            
            # Plot 1: Shots per match with standard deviation
            matches_labels = [f"Jogo {i+1}" for i in range(len(last_n_matches))]
            shots_values = [int(match.get('shots', 0)) for match in last_n_matches]
            
            ax1.bar(matches_labels, shots_values, color='skyblue', alpha=0.7)
            ax1.axhline(y=total_shots/num_matches, color='red', linestyle='--', 
                       label=f'Média: {total_shots/num_matches:.1f}')
            ax1.fill_between(range(len(matches_labels)), 
                           [total_shots/num_matches - shots_std] * len(matches_labels),
                           [total_shots/num_matches + shots_std] * len(matches_labels),
                           alpha=0.3, color='red', label=f'±1 Desvio Padrão: {shots_std:.1f}')
            
            ax1.set_title(f'Chutes por Partida - {player_name}', fontsize=12, fontweight='bold')
            ax1.set_ylabel('Número de Chutes')
            ax1.set_xlabel('Partidas')
            ax1.legend()
            ax1.grid(True, alpha=0.3)
            
            # Plot 2: Goals vs xG comparison
            goals_values = [int(match.get('goals', 0)) for match in last_n_matches]
            xg_values = [float(match.get('xG', 0)) for match in last_n_matches]
            
            x = range(len(matches_labels))
            width = 0.35
            
            ax2.bar([i - width/2 for i in x], goals_values, width, label='Gols', color='green', alpha=0.7)
            ax2.bar([i + width/2 for i in x], xg_values, width, label='xG', color='orange', alpha=0.7)
            
            ax2.set_title(f'Gols vs xG por Partida - {player_name}', fontsize=12, fontweight='bold')
            ax2.set_ylabel('Valor')
            ax2.set_xlabel('Partidas')
            ax2.set_xticks(x)
            ax2.set_xticklabels(matches_labels)
            ax2.legend()
            ax2.grid(True, alpha=0.3)
            
            plt.tight_layout()
            
            # Save plot to a temporary file
            import tempfile
            import os
            with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmpfile:
                plt.savefig(tmpfile.name, dpi=300, bbox_inches='tight')
                plot_path = tmpfile.name
            
            plt.close()
            
            return result, plot_path
            
        except Exception as e:
            plt.close()
            return result, None
        
    except Exception as e:
        return f"❌ Erro ao processar dados: {e}", None

def extract_team_shots_data(html_content):
    if not html_content or html_content.startswith("❌"):
        return "❌ Não foi possível obter dados do time"
    
    players_match = re.search(r'var playersData\s*=\s*JSON\.parse\(\'([^\']+)\'\)', html_content)
    
    if not players_match:
        return "❌ Não foi possível extrair playersData do HTML"
    
    try:
        players_json_str = players_match.group(1)
        players_json_str = players_json_str.encode('utf-8').decode('unicode_escape')
        players_data = json.loads(players_json_str)
        
        if len(players_data) == 0:
            return "❌ Nenhum jogador encontrado para este time"
        
        players_with_shots = []
        for player in players_data:
            try:
                shots = int(player.get('shots', 0))
                if shots > 0:
                    players_with_shots.append({
                        'id': player.get('id', 'N/A'),
                        'name': player.get('player_name', 'N/A'),
                        'shots': shots,
                        'goals': int(player.get('goals', 0)),
                        'xg': float(player.get('xG', 0)),
                        'position': player.get('position', 'N/A'),
                        'games': int(player.get('games', 0))
                    })
            except (ValueError, TypeError):
                continue
        
        # Calculate shots per game average for each player
        for player in players_with_shots:
            if player['games'] > 0:
                player['shots_per_game'] = player['shots'] / player['games']
            else:
                player['shots_per_game'] = 0
        
        # Sort by shots per game average (highest to lowest)
        players_with_shots.sort(key=lambda x: x['shots_per_game'], reverse=True)
        
        result = f"⚽ CHUTES POR JOGADOR (ORDENADOS POR MÉDIA)\n"
        result += "=" * 50 + "\n\n"
        result += f"📊 Total de jogadores com chutes: {len(players_with_shots)}\n"
        result += f"📊 Ordenação: Média de chutes por jogo (maior → menor)\n\n"
        
        for i, player in enumerate(players_with_shots, 1):
            player_link = f"https://understat.com/player/{player['id']}" if player['id'] != 'N/A' else "N/A"
            result += f"{i:2d}. {player['name']}\n"
            result += f"    • Link: {player_link}\n"
            result += f"    • Posição: {player['position']}\n"
            result += f"    • Chutes: {player['shots']}\n"
            result += f"    • Gols: {player['goals']}\n"
            result += f"    • xG: {player['xg']:.2f}\n"
            result += f"    • Jogos: {player['games']}\n"
            result += f"    • Média chutes/jogo: {player['shots_per_game']:.1f}\n"
            result += "\n"
        
        total_shots = sum(p['shots'] for p in players_with_shots)
        total_goals = sum(p['goals'] for p in players_with_shots)
        total_xg = sum(p['xg'] for p in players_with_shots)
        
        result += f"📈 ESTATÍSTICAS GERAIS DO TIME:\n"
        result += "-" * 40 + "\n"
        result += f"Total de chutes: {total_shots}\n"
        result += f"Total de gols: {total_goals}\n"
        result += f"Total xG: {total_xg:.2f}\n"
        result += f"Jogadores com chutes: {len(players_with_shots)}\n"
        
        return result
        
    except Exception as e:
        return f"❌ Erro ao processar dados: {e}"

def analyze_player(player_url, num_matches):
    if not player_url:
        return "❌ Por favor, insira uma URL válida"
    
    if not player_url.startswith("https://understat.com/player/"):
        return "❌ URL deve ser do Understat (https://understat.com/player/ID)"
    
    if num_matches < 1 or num_matches > 50:
        return "❌ Número de partidas deve estar entre 1 e 50"
    
    html_content = get_player_html(player_url)
    result, plot_path = extract_shot_data(html_content, num_matches)
    
    return result, plot_path

def analyze_team(team_url):
    if not team_url:
        return "❌ Por favor, insira uma URL válida"
    
    if not team_url.startswith("https://understat.com/team/"):
        return "❌ URL deve ser do Understat (https://understat.com/team/ID)"
    
    html_content = get_team_html(team_url)
    result = extract_team_shots_data(html_content)
    
    return result

def create_interface():
    with gr.Blocks(title="Análise de Jogadores e Times - Understat", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# 🎯 Análise de Estatísticas - Understat")
        gr.Markdown("### Extraia dados de chutes, gols e xG de jogadores e times")
        
        with gr.Tabs():
            with gr.TabItem("👤 Análise de Jogador"):
                with gr.Row():
                    with gr.Column(scale=2):
                        player_url_input = gr.Textbox(
                            label="URL do Jogador",
                            placeholder="https://understat.com/player/8026",
                            info="Cole a URL do jogador do Understat"
                        )
                        
                        player_matches_slider = gr.Slider(
                            minimum=1,
                            maximum=20,
                            value=5,
                            step=1,
                            label="Número de Partidas",
                            info="Quantas últimas partidas analisar"
                        )
                        
                        analyze_player_btn = gr.Button("🔍 Analisar Jogador", variant="primary", size="lg")
                    
                    with gr.Column(scale=1):
                        gr.Markdown("### 📋 Exemplos de Jogadores:")
                        gr.Markdown("""
                        - **Raphinha:** https://understat.com/player/8026
                        - **Vini Jr:** https://understat.com/player/7008
                        - **Haaland:** https://understat.com/player/8260
                        - **Mbappé:** https://understat.com/player/3423
                        """)
                
                with gr.Row():
                    player_output = gr.Textbox(
                        label="Resultado da Análise",
                        lines=20,
                        max_lines=30,
                        interactive=False
                    )
                    player_plot = gr.Image(
                        label="Gráfico de Estatísticas",
                        visible=True
                    )
                
                analyze_player_btn.click(
                    fn=analyze_player,
                    inputs=[player_url_input, player_matches_slider],
                    outputs=[player_output, player_plot]
                )
            
            with gr.TabItem("🏟️ Análise de Time"):
                with gr.Row():
                    with gr.Column(scale=2):
                        team_url_input = gr.Textbox(
                            label="URL do Time",
                            placeholder="https://understat.com/team/Real_Madrid/2023",
                            info="Cole a URL do time do Understat"
                        )
                        
                        analyze_team_btn = gr.Button("🔍 Analisar Time", variant="primary", size="lg")
                    
                    with gr.Column(scale=1):
                        gr.Markdown("### 📋 Exemplos de Times:")
                        gr.Markdown("""
                        - **Real Madrid:** https://understat.com/team/Real_Madrid/2023
                        - **Barcelona:** https://understat.com/team/Barcelona/2023
                        - **Man City:** https://understat.com/team/Manchester_City/2023
                        - **PSG:** https://understat.com/team/Paris_Saint_Germain/2023
                        """)
                
                team_output = gr.Textbox(
                    label="Resultado da Análise",
                    lines=20,
                    max_lines=30,
                    interactive=False
                )
                
                analyze_team_btn.click(
                    fn=analyze_team,
                    inputs=[team_url_input],
                    outputs=team_output
                )
        
        gr.Markdown("### 💡 Como usar:")
        gr.Markdown("**Para Jogadores:** Cole a URL do jogador, escolha quantas partidas analisar e clique em 'Analisar Jogador'")
        gr.Markdown("**Para Times:** Cole a URL do time e clique em 'Analisar Time' para ver chutes de todos os jogadores")
    
    return demo

if __name__ == "__main__":
    demo = create_interface()
    demo.launch(share=True, server_name="0.0.0.0", server_port=7860)
