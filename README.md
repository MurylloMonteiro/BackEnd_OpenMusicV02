# OpenMusic V2

OpenMusic V2 é uma aplicação de música composta por uma API principal em Python/FastAPI e um serviço separado de busca e reprodução. O domínio e os dados ficam na API; o serviço de conteúdo encapsula a integração atual com o YouTube.

## Como funciona

```text
Cliente ──► MainAPI (FastAPI) ──► SQLite
                  │
                  ├──► ContentScrapingMicroservice ──► YouTube
                  └──► Radio Browser
```

- **MainAPI**: usuários, autenticação JWT, músicas, playlists, busca/reprodução e estações de rádio.
- **ContentScrapingMicroservice**: busca resultados via `youtube-search` e transforma um ID do YouTube em link de reprodução via `pytubefix`.
- **Persistência**: SQLite. No Docker Compose, o arquivo está no volume `openmusic-data`, montado em `/data`.
- **Rádio**: a MainAPI consulta a API pública Radio Browser diretamente; não passa pelo microserviço de scraping.

O serviço de conteúdo está separado para permitir trocar ou ampliar essa integração. Hoje, o código implementa YouTube como fonte; múltiplas fontes e fallback são possibilidades futuras, não comportamentos atuais.

## Requisitos e configuração

Para execução em containers, instale Docker Engine e Docker Compose v2. Configure o segredo JWT antes de iniciar:

```sh
cp MainAPI/.env.example MainAPI/.env
```

Edite `MainAPI/.env` e substitua `JWT_SECRET_KEY` por um segredo aleatório longo. `DATABASE` e `CONTENTSCRP` já têm valores apropriados para a rede do Compose; o Compose também os define para os containers.

## Executar com Docker Compose

Na raiz do repositório:

```sh
docker compose up --build
```

- API principal: `http://localhost:8000` (documentação interativa em `/docs`).
- Microserviço de scraping: `http://localhost:9000`.

Para rodar em segundo plano, acrescente `-d`. Para parar, execute `docker compose down`. O volume de dados é mantido; `docker compose down -v` remove o volume e apaga o banco persistido.

## Rotas principais

Todas as rotas estão na raiz, sem prefixo `/api`.

| Método e rota | Uso | Acesso |
|---|---|---|
| `POST /user` | Criar usuário (`name`, `email`, `password`) | Público |
| `POST /auth` | Login; retorna `JWT` | Público |
| `GET/PUT/DELETE /user` | Consultar, atualizar ou excluir usuário | JWT |
| `POST /search` | Buscar músicas | Público |
| `POST /play` | Resolver link de reprodução | Público |
| `GET/POST/PUT/DELETE /music...` | CRUD de músicas | JWT |
| `GET/POST/PUT/DELETE /playlist...` | Playlists e músicas da playlist | JWT |
| `GET /radio/stations`, `/radio/countries`, `/radio/languages`, `/radio/tags`, `/radio/stations/top` | Consultar catálogo de rádio | Público |
| `GET /radio/stations/by-uuid/{uuid}`, `POST /radio/stations/{uuid}/play` | Detalhar/tocar estação | Público |

Para rotas protegidas, envie `Authorization: Bearer <JWT>`. Os modelos e parâmetros completos estão no Swagger em `/docs`.

O corpo de busca atualmente exige `searchContent`, `requestQuantityMusics` e `artist`. A integração YouTube usa o texto e a quantidade; o campo `artist` não é aplicado no filtro. A busca e o catálogo de rádio mantêm caches em memória, que são perdidos ao reiniciar a API.

## Imagens para um servidor

Construa e exporte as imagens na máquina de build:

```sh
docker compose build
docker save -o openmusic-images.tar openmusicv02-api:latest openmusicv02-content-scraping:latest
```

Transfira `openmusic-images.tar`, `docker-compose.server.yml` e `MainAPI/.env` (por canal seguro) ao servidor. Carregue e inicie:

```sh
docker load -i openmusic-images.tar
docker compose -f docker-compose.server.yml up -d
```

O Compose do servidor usa o mesmo volume nomeado para persistir o SQLite naquele servidor. O banco local não é incluído nas imagens; migre-o separadamente se necessário.
