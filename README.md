# exala-website

Este projeto contém os arquivos estáticos e um serviço em Python para servir a aplicação web.

## Estrutura do Projeto

```text
exala-website/
├── public/
│   ├── index.html
│   └── img/
│       └── exala-logo-withe.png
├── main.py
├── requirements.txt
└── README.md
```

## Como Executar

### Pré-requisitos
- Python 3.8+ instalado.

### Executando o Servidor

Para iniciar o servidor HTTP padrão, execute na raiz do projeto:

```bash
python main.py
```

Por padrão, o servidor estará disponível em:
- **Host:** `0.0.0.0`
- **Porta:** `8081`
- **Endereço local:** [http://localhost:8081](http://localhost:8081)

### Personalização via Parâmetros da Linha de Comando

Você pode especificar uma porta ou host diferente utilizando os argumentos `--port` e `--host`:

```bash
python main.py --port 3000 --host 127.0.0.1
```

### Personalização via Variáveis de Ambiente

Também é possível definir as variáveis de ambiente `PORT` e `HOST`:

```bash
PORT=8080 HOST=127.0.0.1 python main.py
```

## Dependências

Este projeto utiliza a biblioteca padrão do Python (`http.server`, `argparse`, `os`, `sys`, `functools`), portanto não exige a instalação de dependências de terceiros via `pip`.
