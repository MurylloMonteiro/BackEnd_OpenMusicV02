# OpenMusic V2

O **OpenMusic V2** utiliza uma **arquitetura híbrida**, combinando uma aplicação principal monolítica com microserviços especializados.

## Arquitetura

A **OpenMusic API** é responsável pelo núcleo da aplicação, incluindo:

* Usuários
* Playlists
* Dados e metadados
* Autenticação
* Entrega das informações necessárias para reprodução

A resolução das fontes de reprodução fica separada em um **microserviço**, responsável por buscar a música em diferentes plataformas e selecionar a melhor fonte disponível.

```text
              OpenMusic API
                    │
                    ▼
             Music Resolver
              /     |     \
             ▼      ▼      ▼
          Fonte A Fonte B Fonte C
```

## Por que essa abordagem?

A parte de resolução é a mais crítica e sujeita a mudanças e falhas externas. Por isso, ela pode ser **escalada independentemente** da aplicação principal.

A utilização de múltiplas fontes também permite implementar **fallbacks**, reduzindo a dependência de uma única plataforma.

### Objetivos

* Escalar o componente mais crítico de forma independente;
* Reduzir o impacto de falhas externas;
* Facilitar a adição de novas fontes;
* Manter o núcleo da aplicação simples e centralizado;
* Permitir que o sistema evolua gradualmente.

> **OpenMusic V2: um core simples, com serviços especializados e escaláveis.**

## Executar com Docker

Requisitos: Docker Engine e Docker Compose v2.

1. Crie `MainAPI/.env` a partir do exemplo e defina uma chave JWT segura:

   ```sh
   cp MainAPI/.env.example MainAPI/.env
   ```

2. Na raiz do projeto, construa e inicie os dois serviços:

   ```sh
   docker compose up --build
   ```

A API principal fica em `http://localhost:8000` e o microserviço de scraping em
`http://localhost:9000`. O banco SQLite é armazenado no volume Docker
`openmusic-data` e permanece disponível após reiniciar os containers.

Para executar em segundo plano, use `docker compose up --build -d`. Para parar,
use `docker compose down`. Os dados do banco são mantidos; `docker compose down -v`
também remove o volume e apaga o banco persistido.

### Enviar as imagens para um servidor

Construa e salve as duas imagens em um arquivo:

```sh
sudo docker compose build
sudo docker save -o openmusic-images.tar openmusicv02-api:latest openmusicv02-content-scraping:latest
```

Envie `openmusic-images.tar`, `docker-compose.server.yml` e o arquivo
`MainAPI/.env` (transfira este último por um canal seguro) ao servidor. No
servidor, carregue as imagens e inicie os serviços:

```sh
sudo docker load -i openmusic-images.tar
sudo docker compose -f docker-compose.server.yml up -d
```

Esse fluxo envia imagens Docker; o banco fica em um volume persistente separado
no servidor. Para migrar um banco existente, faça backup dele separadamente.
