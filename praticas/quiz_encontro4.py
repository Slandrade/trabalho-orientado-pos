"""Entrega do Encontro 4: identificação, Trabalho Orientado, quiz e as decisões do seu RAG.

Preencha os campos abaixo e rode:
    python praticas/quiz_encontro4.py
As perguntas estão em praticas/QUIZ4.md.
"""

ALUNO = "Silas Leandro de Andrade Souza"            # seu nome completo
MATRICULA = "1681159"        # opcional

# Trabalho Orientado: que documentos e imagens do seu domínio você pretende usar? (não precisa tê-los indexado)
DOCUMENTOS = "Políticas corporativas de reembolso de despesas em PDF (regras, limites por categoria e fluxos de aprovação), além de cupons fiscais e recibos fictícios em imagem/PDF (sem dados pessoais)."

RESPOSTAS = {
    1: "b",   # a, b, c ou d
    2: "c",
    3: "a",
    4: "c",
    5: "b",
    6: "d",
    7: "a",
    8: "b",
    9: "b",
    10: "c",
}

# As decisões do seu RAG, em uma ou duas frases cada (vão para o relatório final):
CHUNK = "800 caracteres com sobreposição de 150 caracteres: na Prática 9, preservou melhor o contexto e obteve MRR superior na busca híbrida (0,81 vs 0,78 com chunk 300) e na léxica (0,93 vs 0,87), mantendo frases de fronteira inteiras."
BUSCA = "híbrida (RRF combinando BM25 e semântica): na Prática 9 (24 perguntas, chunk 800), obteve acerto@1=0,71, acerto@3=0,88, acerto@5=0,96 e MRR=0,81 (e 88% corretas / 100% fiéis no juiz), unindo precisão em códigos/valores exatos (BM25) com paráfrases (semântica)."
FIGURAS = "descrição pelo modelo de visão na indexação: como visto nas Práticas 6 e 8, cupons, recibos e painéis possuem textos e legendas visuais nos pixels que o CLIP não lê em detalhes; descrever uma única vez na indexação torna o conteúdo pesquisável e citável."


if __name__ == "__main__":
    faltando = [q for q, r in RESPOSTAS.items() if str(r).strip().lower() not in ("a", "b", "c", "d")]
    decisoes = {"chunk": CHUNK, "busca": BUSCA, "figuras": FIGURAS}
    print("Aluno:", ALUNO or "NOME NÃO PREENCHIDO")
    print("Documentos do Trabalho Orientado:", DOCUMENTOS or "FALTANDO")
    print("Respostas:", {q: str(r).strip().lower() for q, r in RESPOSTAS.items()})
    for nome, valor in decisoes.items():
        print(f"Decisão sobre {nome}:", "preenchida" if valor.strip() else "FALTANDO")
    if faltando:
        print("Atenção, perguntas sem resposta válida:", faltando)
    elif ALUNO and DOCUMENTOS.strip() and all(v.strip() for v in decisoes.values()):
        print("Entrega completa. Envie só este arquivo, praticas/quiz_encontro4.py, pelo portal.")
