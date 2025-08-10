# editor imagem

usa python e streamlit e opencv

# para usar 
precisa instalar
pip install -r requirements.txt

# rodar
streamlit run app.py

o sistema abre no navegador
pode mandar imagem por upload ou webcam
tem rotação escala cisalhamento
tem brilho contraste gamma
pode usar filtro negativo
tambem tem transformação log
as coisas são aplicadas em sequencia

# arquivos
app.py roda o programa
utils.py converte imagem rgb e bgr
transformacoes.py faz as alterações
pipeline.py chama as funções
requirements.txt lista bibliotecas

pra baixar a imagem mexida tem um botão no fim
