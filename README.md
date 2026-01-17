# Consulta de Clima em Tempo Real com Python

Projeto **100% autoral** desenvolvido em Python para consultar dados climáticos em tempo real utilizando a **WeatherAPI**. A aplicação consome uma API externa, processa a resposta e retorna informações estruturadas sobre o clima atual de uma cidade.

> Projeto desenvolvido por **Caio Marques** como base para futura transformação em uma **API REST com FastAPI** e possível sistema escalável de monitoramento climático.

---

## 🎯 Objetivo do Projeto

Criar um serviço capaz de:

* Consultar o clima atual de qualquer cidade
* Estruturar os dados em um formato limpo e reutilizável
* Servir como base para evolução em uma API pública ou privada

Esse projeto foca em **integração com serviços externos, tratamento de respostas e estruturação de dados**, habilidades essenciais para sistemas backend modernos.

---

## ⚙️ Solução Desenvolvida

A aplicação realiza:

1. Envio de requisição HTTP para a WeatherAPI
2. Validação do status da resposta
3. Extração dos principais dados climáticos
4. Retorno das informações em formato de dicionário Python
5. Exibição formatada no terminal

---

## 🧠 O que eu aprendi com este projeto

* Consumo de APIs REST externas com **Requests**
* Uso de parâmetros em requisições HTTP
* Tratamento de respostas JSON
* Estruturação de dados para reutilização futura em APIs
* Separação entre lógica de negócio e camada de apresentação

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.10+**
* **Requests** — Requisições HTTP
* **WeatherAPI** — Serviço externo de dados climáticos
* **Pprint** — Exibição formatada no terminal

---

## 📂 Estrutura do Projeto

```bash
📁 consulta-clima-python
 ├── main.py
 └── README.md
```

---

## ▶️ Como Executar o Projeto

### 1️⃣ Clone o repositório

```bash
git clone https://github.com/seu-usuario/consulta-clima-python.git
cd consulta-clima-python
```

### 2️⃣ Crie e ative o ambiente virtual

```bash
python -m venv venv

# Windows
venv\\Scripts\\activate

# Linux/Mac
source venv/bin/activate
```

### 3️⃣ Instale as dependências

```bash
pip install requests
```

### 4️⃣ Configure sua API Key

Crie uma variável de ambiente chamada `WEATHER_API_KEY` e atualize o código para usar:

```python
import os
api_key = os.getenv("WEATHER_API_KEY")
```

> ⚠️ **Nunca suba sua API Key para o GitHub.** Use variáveis de ambiente para manter suas credenciais seguras.

---

## 🌐 Exemplo de Saída

```json
{
  "local": "Rio de Janeiro",
  "temperatura": 27,
  "condição": "Parcialmente nublado",
  "umidade": 78
}
```

---

## 🔮 Roadmap — Evolução para API

* 🚀 Criar endpoint REST com **FastAPI** (`/clima?cidade=`)
* ⚡ Implementar cache com **Redis** para reduzir chamadas externas
* 🗄️ Salvar histórico de consultas em banco de dados
* 🔐 Adicionar rate limit e autenticação por token
* 🐳 Containerizar com Docker
* ☁️ Deploy em nuvem (Railway, Render ou AWS)

---

## 🧑‍💻 Autor

Desenvolvido por **Caio Marques**
🎯 Ciência da Computação | Backend | APIs | Sistemas Distribuídos | IA

---

## ⭐ Considerações Finais

Este projeto representa a base de um **serviço de dados climáticos escalável**, podendo evoluir para um sistema completo com autenticação, cache, persistência e deploy em produção.

Se você curtiu, deixa uma ⭐ no repositório — isso ajuda demais a fortalecer meu portfólio! 🚀🔥
