import os
from datetime import datetime
import gradio as gr
import pandas as pd


ARQUIVO_CSV = "pacientes.csv"

def cadastrar_paciente(nome, idade, convenio, prioridade, motivo):
    # 1. Criar a linha com a data/hora atual e os dados recebidos
    linha = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nome": nome,
        "idade": idade,
        "convenio": convenio,
        "prioridade": prioridade,
        "motivo": motivo,
    }

    # 2. Transformar essa linha em uma estrutura de tabela (DataFrame)
    novo = pd.DataFrame([linha])

    # 3. Verificar se o arquivo CSV já existe no seu computador
    if os.path.exists(ARQUIVO_CSV):
        # Se JÁ existe: adiciona a linha no final (mode="a" de append) sem repetir o cabeçalho
        novo.to_csv(ARQUIVO_CSV, mode="a", header=False, index=False)
    else:
        # Se NÃO existe: cria o arquivo do zero (mode="w" de write) incluindo o cabeçalho
        novo.to_csv(ARQUIVO_CSV, mode="w", header=True, index=False)

    # 4. Devolve duas respostas para a tela: a mensagem de sucesso e a tabela atualizada
    return "Paciente cadastrado com sucesso!", pd.read_csv(ARQUIVO_CSV).tail(5)

# 5. Contrução da Interface Web
with gr.Blocks() as demo:
    gr.Markdown("## Cadastro de Pacientes (Gradio)")

    #Criando os 5 campos de entrada (Inputs)
    nome = gr.Textbox(label="Nome do paciente")
    idade = gr.Number(label="Idade", precision=0)
    convenio = gr.Dropdown(
        ["Particular", "Unimed", "Bradesco Saúde", "SulAmérica", "Outro"],
        label="Convênio",
)
    prioridade = gr.Slider(1, 5, step=1, label="Prioridade do atendimento")
    motivo = gr.Textbox(label="Motivo da consulta / observações", lines=3)

    # Criando o botão de ação
    botao = gr.Button("Cadastrar")

    # Criando as áreas de saída de dados (Outputs)
    saida_msg = gr.Textbox(label="Status", interactive=False)
    tabela = gr.Dataframe(label="Últimos pacientes cadastrados")

    # Conectando o clique do botão à nossa função Python
    botao.click(
        fn=cadastrar_paciente,
        inputs=[nome, idade, convenio, prioridade, motivo],
        outputs=[saida_msg, tabela],
    )
# 6. Colocar o aplicativo no ar
demo.launch()


    
