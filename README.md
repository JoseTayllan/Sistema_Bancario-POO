# 🏦 Sistema Bancário Orientado a Objetos (POO)

Projeto desenvolvido com foco educacional para aplicar conceitos de **Programação Orientada a Objetos** a partir de um **Diagrama UML**.

O sistema simula operações bancárias como:

- Criação de usuários
- Criação de contas correntes
- Depósitos
- Saques
- Extrato
- Histórico de transações

---

## 🎯 Objetivo do Projeto

Converter um sistema procedural (funções + dicionários) em um modelo **orientado a objetos**, seguindo um diagrama UML com:

- Interfaces
- Herança
- Composição
- Encapsulamento
- Polimorfismo

---

## 🧠 Conceitos de POO Aplicados

| Conceito | Onde foi aplicado |
|---------|-------------------|
| Abstração | Interface `Transacao` |
| Herança | `ContaCorrente → Conta` |
| Herança | `PessoaFisica → Cliente` |
| Composição | `Conta → Historico` |
| Agregação | `Cliente → Contas` |
| Polimorfismo | `registrar()` em Saque e Depósito |
| Encapsulamento | Manipulação do saldo via métodos |

---

## 🏗️ Estrutura de Classes
Cliente

└── PessoaFisica

Conta

└── ContaCorrente

Transacao (Interface)

├── Deposito

└── Saque

Historico

---

## 🔄 Diagrama UML (Referência do Projeto)

> O código foi implementado com base no seguinte modelo estrutural:

- Cliente possui contas
- Conta possui histórico
- Transações registram no histórico
- ContaCorrente possui limites de saque

---

## ⚙️ Funcionalidades

### 👤 Usuários
- Criar pessoa física
- Validação por CPF

### 💳 Contas
- Criar conta corrente
- Associar ao cliente

### 💰 Transações
- Depósito
- Saque com regras:
  - Limite por saque
  - Limite de quantidade

### 🧾 Extrato
- Lista transações
- Mostra saldo atual
- Data e hora das operações

### 🪵 Log
Decorator registra:
[LOG] 2026-02-08 10:30:21 | Transação: registrar

---

## 🖥️ Menu do Sistema
========== MENU ==========

[u] Criar Usuário
[c] Criar Conta Corrente

[l] Listar Contas

[d] Depositar

[s] Sacar

[e] Extrato

[q] Sair


---

## 🚀 Como Executar

### 1️⃣ Clonar ou baixar o projeto

```bash
git clone https://github.com/seu-repo/sistema-bancario-poo
ou apenas baixe o .py.
```

2️⃣ Executar

```bash
python sistema_bancario.py
```
🧪 Exemplo de Uso
```bash
[u] Criar Usuário
Nome: José
CPF: 123
Data nascimento: 01-01-2000
Endereço: Rua A

[c] Criar Conta
CPF: 123

[d] Depositar
Valor: 1000

[s] Sacar
Valor: 200

[e] Extrato
```
Saída:
```bash
Deposito - R$ 1000.00
Saque - R$ 200.00

Saldo: R$ 800.00

```
📂 Estrutura do Projeto
```bash
sistema_bancario.py
test_sistema_bancario.py
README.md

```
(Projeto educacional em arquivo único para facilitar estudo.)

📚 Aprendizados

Este projeto permite praticar:

- Leitura de UML

- Modelagem de domínio

- Conversão procedural → POO

- Interfaces em Python (ABC)

- Decorators

- Boas práticas de encapsulamento
----
🔮 Possíveis Melhorias Futuras

- Transferência entre contas

- Persistência em banco de dados

- API REST (FastAPI / Flask)

- Interface gráfica

- Exportação de extrato PDF

- Testes automatizados
----
👨‍💻 Autor: ***José Tayllan Pinto Almeida.***

Projeto desenvolvido para fins de estudo em Programação Orientada a Objetos.

📜 Licença

Uso livre para aprendizado.

