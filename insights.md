# $$\color{orange}{\text{💡 Insights do Desafio (AWS Step Functions)}}$$

### $$\color{orange}{\text{1. Organização do Fluxo}}$$
* O **Step Functions** funciona como um maestro: ele decide a ordem de cada etapa, permitindo que o código em Python (Lambda) se preocupe apenas com a lógica da tarefa.

### $$\color{orange}{\text{2. Uso Eficiente do S3}}$$
* Como o Step Functions não deve carregar arquivos pesados diretamente, o **S3** entra como o "depósito". Passamos apenas o nome do arquivo no fluxo JSON, economizando recursos e permitindo processar qualquer tamanho de arquivo.

### $$\color{orange}{\text{3. Tratamento de Erros (Resiliência)}}$$
* Com os recursos de **Retry** e **Catch**, a aplicação ganha tolerância a falhas: se der um pequeno erro de rede, o sistema tenta de novo sozinho; se o erro persistir, ele encaminha para um caminho de falha controlado sem travar a execução.

### $$\color{orange}{\text{4. Facilidade de Teste e Monitoramento}}$$
* A interface visual do Step Functions facilita identificar rapidamente em qual etapa o processo passou ou onde ocorreu um erro, agilizando muito a depuração (*debug*).
