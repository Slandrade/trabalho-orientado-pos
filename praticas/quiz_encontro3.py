"""Entrega do Encontro 3: identificação, Trabalho Orientado, quiz e reflexão sobre a interface.

Preencha os campos abaixo e rode:
    python praticas/quiz_encontro3.py
As perguntas estão em praticas/QUIZ3.md.
"""

ALUNO = "Silas Leandro de Andrade Souza"            # seu nome completo
MATRICULA = "1681159"        # opcional

# Trabalho Orientado: o tema (pode ter mudado desde o Encontro 2) e a interface que você imagina.
TEMA_TRABALHO = "Assistente multimodal de triagem de documentos financeiros (reembolso de despesas corporativas) que recebe imagem, PDF ou áudio, valida campos obrigatórios e estima custos de processamento."
INTERFACE = "Upload de imagem/PDF de recibos ou gravação de áudio com pergunta; retorna a transcrição ou imagem enviada, a validação dos campos obrigatórios com decisão de triagem (aprovação automática ou revisão humana) e o painel de consumo (tokens, latência e custo)."

RESPOSTAS = {
    1: "b",   # a, b, c ou d
    2: "c",
    3: "a",
    4: "a",
    5: "d",
    6: "c",
    7: "b",
    8: "a",
    9: "b",
    10: "c",
    11: "b",
}

# Prática 4: qual estratégia de memória você usaria no seu Trabalho Orientado, e por quê? (custo e o que precisa ser lembrado)
ESTRATEGIA_MEMORIA = "resumo (com max_turnos=2): como observado na Prática 4, reduz significativamente os tokens de entrada frente à estratégia completa (7183 vs 10699 tokens no roteiro), evitando reenviar imagens pesadas a cada turno, enquanto preserva em texto os dados já extraídos na triagem (emitente, valores e decisão) para perguntas de acompanhamento."


if __name__ == "__main__":
    faltando = [q for q, r in RESPOSTAS.items() if str(r).strip().lower() not in ("a", "b", "c", "d")]
    print("Aluno:", ALUNO or "NOME NÃO PREENCHIDO")
    print("Tema do Trabalho Orientado:", TEMA_TRABALHO or "AINDA NÃO DEFINIDO")
    print("Interface imaginada:", INTERFACE or "FALTANDO")
    print("Respostas:", {q: str(r).strip().lower() for q, r in RESPOSTAS.items()})
    print("Estratégia de memória:", "preenchida" if ESTRATEGIA_MEMORIA.strip() else "FALTANDO")
    if faltando:
        print("Atenção, perguntas sem resposta válida:", faltando)
    elif ALUNO and INTERFACE.strip() and ESTRATEGIA_MEMORIA.strip():
        print("Entrega completa. Envie o link do seu repositório (ou o .zip, sem .env e sem .venv) pelo portal.")
