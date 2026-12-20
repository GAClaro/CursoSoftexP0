# LexTriagem — etapa preparatória do P0

## Problema

Um advogado que recebe solicitações de potenciais clientes precisa organizar mensagens informais em informações estruturadas para análise posterior, porque hoje esse trabalho é manual.

A aplicação acadêmica utilizará apenas exemplos fictícios e um único modelo de linguagem para interpretar textos livres, inclusive mensagens ambíguas que não seguem um formato fixo. Não emitirá pareceres jurídicos nem armazenará dados.

## Estado atual

Este primeiro incremento lê e valida uma linha de texto e constrói a solicitação ao modelo. Para fins de verificação, exibe o prompt no terminal. Ainda **não chama um LLM** e não equivale à entrega p0-basico.

O provedor, o modelo, o protocolo de acesso e a configuração das credenciais serão definidos após consultar as orientações do Instituto Hardware. A integração e as dependências serão incluídas no próximo incremento.

## Executar esta etapa

Requisito: Python 3.10 ou superior. Nesta etapa, apenas a biblioteca padrão é usada.

Abra o PowerShell ou terminal na pasta do projeto:

```powershell
py main.py
```

Em outros ambientes, use `python main.py` ou `python3 main.py`, conforme a instalação.

Exemplo fictício: `Comprei um apartamento na planta e a entrega atrasou. Gostaria de saber quais são minhas opções.`

A saída desta etapa é o prompt preparado, não uma resposta gerada pelo modelo.

## Testar sem API

```powershell
py -m unittest -v
```

Os testes verificam a montagem do prompt, o tratamento de texto vazio e a remoção de espaços externos.
