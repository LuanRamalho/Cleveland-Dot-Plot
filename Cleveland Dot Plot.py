import matplotlib.pyplot as plt

# Dados de exemplo
products = ["Product A", "Product B", "Product C", "Product D", "Product E"]
sales = [120, 90, 150, 70, 110]

# Configuração do tamanho da figura
plt.figure(figsize=(8, 5))

# Cria as linhas horizontais que conectam o eixo Y ao ponto
plt.hlines(y=products, xmin=0, xmax=sales)

# Desenha os pontos (o "o" define o marcador como um círculo)
plt.plot(sales, products, "o")

# Títulos e rótulos
plt.title("Sales Comparison - Cleveland Dot Plot")
plt.xlabel("Sales")
plt.ylabel("Products")

# Adiciona uma grade apenas no eixo X para facilitar a leitura
plt.grid(axis='x', linestyle='--', alpha=0.5)

# Exibe o gráfico
plt.show()