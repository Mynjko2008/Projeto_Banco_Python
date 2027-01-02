# Projeto Banco Python

Um projeto de simulação bancária desenvolvido em Python, com foco nos conceitos de **Programação Orientada a Objetos (POO)**. A aplicação representa diferentes modalidades de contas bancárias, permitindo realizar operações financeiras, consultar saldos e acompanhar o histórico de transações.

## Sobre o projeto

O projeto foi desenvolvido para praticar conceitos fundamentais da programação orientada a objetos, utilizando classes, herança, encapsulamento, sobrescrita de métodos e métodos estáticos.

A aplicação simula o funcionamento de três modalidades de contas bancárias, cada uma com suas próprias regras de operação e cálculo de tarifas.

## Funcionalidades

- Criação de contas bancárias.
- Depósitos e saques.
- Transferências entre contas.
- Consulta de saldo.
- Registro automático de transações.
- Emissão de extratos bancários.
- Aplicação de juros em contas poupança.
- Cálculo de tarifas conforme a modalidade da conta.
- Simulação de operações com valores aleatórios.

## Modalidades de conta

| Modalidade | Características |
|---|---|
| Conta Corrente | Permite saques utilizando um limite adicional de R$ 500,00. |
| Conta Poupança | Permite aplicar juros de 0,5% sobre o saldo. |
| Conta Universitária | Possui limite de R$ 2.000,00 por operação e isenção de tarifas. |

## Estrutura do projeto

```text
Projeto_Banco_Python/
├── Banco_POO.py
├── README.md
└── LICENSE
```

## Tecnologias e conceitos

- **Python 3:** linguagem utilizada no desenvolvimento.
- **POO:** organização do código por meio de classes e objetos.
- **Herança:** compartilhamento de características entre diferentes modalidades de conta.
- **Encapsulamento:** utilização de atributos protegidos para representar os dados das contas.
- **Polimorfismo:** sobrescrita de métodos como `sacar()` e `calcular_tarifa()`.
- **Métodos estáticos:** implementação de cálculos na classe `CalculadoraTarifas`.
- **Listas e dicionários:** armazenamento do histórico de transações.
- **Módulos `datetime` e `random`:** registro de datas e geração de operações aleatórias.

## Como executar

**1. Clone o repositório:**

```bash
git clone https://github.com/Mynjko2008/Projeto_Banco_Python.git
```

**2. Acesse a pasta:**

```bash
cd Projeto_Banco_Python
```

**3. Execute o programa:**

```bash
python Banco_POO.py
```

Não é necessário instalar bibliotecas externas. O projeto utiliza apenas módulos nativos do Python.

## Organização das classes

### `ContaBancaria`

Classe base responsável pelas operações comuns entre as modalidades de conta:

- Depósito;
- Saque;
- Transferência;
- Consulta de saldo;
- Emissão de extrato;
- Registro de transações.

### `ContaCorrente`

Herda de `ContaBancaria` e implementa um limite adicional para saques, além de uma regra própria de cálculo de tarifas.

### `ContaPoupanca`

Herda de `ContaBancaria` e adiciona a funcionalidade de aplicação de juros sobre o saldo disponível.

### `ContaUniversitaria`

Herda de `ContaBancaria` e implementa limites específicos para saques e transferências, além da isenção de tarifas.

### `CalculadoraTarifas`

Classe responsável por centralizar os cálculos de tarifas, considerando:

- Tarifa base;
- Quantidade de transações;
- Saldo disponível na conta.

## Limitações conhecidas

O projeto possui caráter educacional e algumas funcionalidades podem ser aprimoradas:

- Não possui interface gráfica ou interação por menu.
- Os dados das contas e transações permanecem apenas em memória durante a execução.
- As operações não possuem validação completa para valores negativos ou inválidos.
- As tarifas são calculadas, mas não são descontadas automaticamente.
- As operações aleatórias são utilizadas apenas para demonstrar o funcionamento das classes.
- Não existe integração com sistemas bancários ou instituições financeiras.

## Possíveis melhorias

- Implementar validações para todas as operações financeiras.
- Criar um menu interativo no terminal.
- Adicionar persistência de dados utilizando arquivos ou banco de dados.
- Implementar a cobrança efetiva das tarifas.
- Criar testes automatizados para as regras de cada modalidade.
- Desenvolver uma interface gráfica para a aplicação.

## Objetivo acadêmico

Este projeto representa um exercício prático de aplicação dos conceitos de Programação Orientada a Objetos em Python, demonstrando como diferentes entidades podem compartilhar comportamentos e, ao mesmo tempo, implementar regras específicas por meio de herança e polimorfismo.
