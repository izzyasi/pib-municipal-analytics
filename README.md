# Projeto de predição de PIB municipal

### Visão Geral
Este repositório documenta o desenvolvimento de um modelo de Machine Learning voltado para a estimativa do Produto Interno Bruto (PIB) de municípios brasileiros. O trabalho foi realizado com o objetivo de explorar a relação entre indicadores socioeconômicos e o desempenho econômico local, utilizando uma abordagem de Ciência de Dados de ponta a ponta.

O projeto abrange desde a limpeza e preparação de dados brutos até a criação de uma aplicação web funcional, onde é possível realizar previsões de forma interativa.

### Metodologia e Desenvolvimento
O processo de construção do modelo seguiu as etapas fundamentais da análise de dados:

* **Preparação de Dados:** O dataset original passou por um tratamento rigoroso para lidar com valores ausentes e inconsistências. Optou-se pelo preenchimento de lacunas via mediana e, em seguida, pela limpeza de registros que não apresentavam dados estatisticamente relevantes.
* **Engenharia de Recursos:** Selecionei variáveis chave como população, densidade demográfica, índice de desenvolvimento humano (IDHM), taxa de empreendedorismo e a condição do município como capital. A variável de servidores públicos também foi mantida, dado seu alto impacto na correlação com o PIB.
* **Modelagem:** Comparei o desempenho de diversos algoritmos, incluindo Regressão Linear, Random Forest e XGBoost. A escolha final recaiu sobre o modelo de K-Nearest Neighbors (KNN), que demonstrou maior precisão após o devido ajuste de escala (StandardScaler) e a definição do número ideal de vizinhos (k=3).
* **Aplicação:** Para tornar o modelo acessível, desenvolvi uma interface simples utilizando o framework Streamlit. Esta aplicação permite que qualquer pessoa insira os dados demográficos de um município e obtenha uma estimativa precisa do seu PIB em tempo real.

### Resultados obtidos
O modelo alcançou um coeficiente de determinação (R²) de 0.95. Este resultado indica que o modelo consegue explicar 95% da variação observada nos PIBs municipais com base nos dados fornecidos, demonstrando ser uma ferramenta robusta para análises econômicas de curto prazo.

### Tecnologias e Ferramentas
O desenvolvimento foi realizado utilizando Python, com o suporte das seguintes bibliotecas:
* **Pandas:** Manipulação e limpeza de estruturas de dados.
* **NumPy:** Base para a computação numérica e álgebra linear, utilizada implicitamente em todos os cálculos vetoriais.
* **Scikit-Learn:** Implementação dos algoritmos de aprendizado de máquina e normalização.
* **Streamlit:** Criação da aplicação web interativa.
* **Joblib:** Serialização e salvamento do modelo treinado e dos parâmetros de escala.