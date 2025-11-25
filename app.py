from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

SITE = {
    "name": "Gabriel Augusto Neves Miranda",
    "title": "Estudante de Engenharia da Computação",
    "email": "gabrielmiranda@alunos.fho.edu.br",
    "linkedin": "https://www.linkedin.com/in/gabriel-augusto-neves-miranda-462b05384",
    "github": "https://github.com/gabrielmiranda-droid",
    "bio": (
        "Estudante de Engenharia da Computação na FHO, com experiência em manutenção industrial "
        "e projetos de acessibilidade que unem tecnologia e impacto social. Apaixonado por programação, "
        "inovação e automação, busco oportunidades em desenvolvimento de software e intercâmbio internacional."
    ),
}

PROJETOS = [
    {
        "id": 1,
        "titulo": "Ponte de Macarrão",
        "descricao_curta": "Ponte feita de macarrão para teste de força de treliças.",
        "descricao": (
            "Desenvolvi uma ponte de macarrão projetada para maximizar resistência estrutural com o mínimo de material. "
            "Utilizando conceitos de Estática e otimização de treliças, a estrutura atingiu 60 kg de carga suportada antes da ruptura. "
            "O projeto destacou análise de forças, distribuição de peso, cálculos de resistência e testes práticos, comprovando eficiência "
            "no design e excelente desempenho mecânico."
        ),
        "imagem": "img/projeto1.jpg",
        "tecnologias": ["Macarrão", "Fio dental", "Durepox", "Resina"],
        "github": "",
        "em_andamento": False,
    },
    {
        "id": 2,
        "titulo": "Acendedor de Luz Acessível",
        "descricao_curta": "Projeto em andamento.",
        "descricao": "Projeto em andamento. Em breve mais detalhes sobre o acendedor de luz acessível.",
        "imagem": "img/projeto2.jpg",
        "tecnologias": [],
        "github": "",
        "em_andamento": True,
    },
    {
        "id": 3,
        "titulo": "Projeto 3",
        "descricao_curta": "Projeto em andamento.",
        "descricao": "Projeto em andamento. Em breve mais detalhes.",
        "imagem": "img/projeto3.jpg",
        "tecnologias": [],
        "github": "",
        "em_andamento": True,
    },
]

@app.context_processor
def inject_site():
    return dict(site=SITE)

@app.route("/")
def index():
    return render_template("index.html", projetos=PROJETOS)

@app.route("/projetos")
def projetos():
    return render_template("projetos.html", projetos=PROJETOS)

@app.route("/projeto/<int:pid>")
def projeto_detalhe(pid):
    projeto = next((p for p in PROJETOS if p["id"] == pid), None)
    return render_template("projeto_detalhe.html", projeto=projeto)

@app.route("/artigos")
def artigos():
    return render_template("artigos.html")

@app.route("/contato")
def contato():
    return render_template("contato.html")

@app.route("/download-cv")
def download_cv():
    return send_from_directory(
        directory=os.path.join(app.root_path, "static"),
        path="curriculo.pdf",
        as_attachment=True,
    )

if __name__ == "__main__":
    app.run(debug=True)
