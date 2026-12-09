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
- **Persistência**: MySQL externo, já provisionado fora dos containers da aplicação.
- **Rádio**: a MainAPI consulta a API pública Radio Browser diretamente; não passa pelo microserviço de scraping.

O serviço de conteúdo está separado para permitir trocar ou ampliar essa integração. Hoje, o código implementa YouTube como fonte; múltiplas fontes e fallback são possibilidades futuras, não comportamentos atuais.

## Requisitos e configuração

Para execução em containers, instale Docker Engine e Docker Compose v2. Configure a conexão MySQL e os segredos em `MainAPI/.env`:

```sh
cp MainAPI/.env.example MainAPI/.env
```

Preencha `DATABASE`, `DATABASEUSER`, `DATABASEPASSWORD`, `DATABASEHOST` e `DATABASEPORT` com os dados do MySQL existente. O host precisa ser acessível a partir dos containers; `localhost` aponta para o container da API. Substitua `JWT_SECRET_KEY` por um segredo aleatório longo. O Compose define `CONTENTSCRP` para a rede interna.

## Executar com Docker Compose

Na raiz do repositório:

```sh
docker compose up --build
```

- API principal: `http://localhost:8000` (documentação interativa em `/docs`).
- Microserviço de scraping: `http://localhost:9000`.

Para rodar em segundo plano, acrescente `-d`. Para parar, execute `docker compose down`. Os dados do MySQL externo não são removidos por esse comando.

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

## Publicação do microserviço no servidor

O workflow `.github/workflows/deploy.yml` constrói e publica imagens no GitHub Container Registry (GHCR). Mudanças em `ContentScrapingMicroservice/` publicam e atualizam somente `content-scraping`; mudanças em `MainAPI/` publicam e atualizam somente `main-api`. Mudanças em `docker-compose.server.yml` ou no workflow, e a execução manual, processam ambos. Cada imagem recebe uma tag `sha-<commit>` e a tag móvel `main`; o deploy usa a tag do commit. O build da MainAPI usa `MainAPI/Dockerfile`, cujo `.dockerignore` exclui `.env`.

### Pré-requisitos e configuração inicial

- Ative GitHub Actions no repositório e permita que o workflow publique pacotes (permissão `packages: write` já limitada ao job de publicação).
- Cadastre o **repository secret** `DEPLOY_SSH_KEY` no GitHub: chave privada SSH PEM/OpenSSH codificada em base64 (o workflow decodifica sem imprimir o conteúdo). O endereço `192.168.5.109` e o usuário `rato` permanecem configurados no workflow, conforme a configuração de deploy existente.
- A chave pública do servidor já conhecida pelo projeto fica fixada no workflow, e a conexão exige `StrictHostKeyChecking=yes`. Se o servidor mudar de endereço ou chave, atualize as referências após verificar a chave por um canal confiável.
- Opcionalmente, cadastre a **repository variable** `DEPLOY_PATH`; o padrão é `/home/rato/openmusic`.
- O usuário SSH precisa acessar `~/openmusic` (ou `DEPLOY_PATH`), gravar `docker-compose.server.yml` e executar `docker compose` e comandos Docker. Restrinja a chave/conta ao servidor e às permissões necessárias.
- Na primeira vez, deixe os pacotes GHCR privados e faça login **no servidor** com um token classic do GitHub com somente `read:packages`, pertencente a uma conta que tenha acesso aos pacotes. O token não vai para o repositório nem para o workflow:

  ```sh
  printf '%s' "$GHCR_READ_TOKEN" | docker login ghcr.io --username SEU_USUARIO --password-stdin
  ```

  Guarde esse login no armazenamento seguro do Docker do usuário de deploy. Instale Docker Engine e Compose v2 e mantenha `~/openmusic/MainAPI/.env` no servidor. O workflow envia somente o Compose; nunca copia, lê ou substitui esse `.env`.

### Disparar e verificar

Faça push de uma alteração relevante em `main` ou abra **Actions → Publish and deploy OpenMusic services → Run workflow** para iniciar manualmente. O deploy espera a publicação completar, envia o Compose, puxa a tag `sha-<commit>` para os serviços alterados e recria somente esses serviços com `--no-deps --no-build`. Falhas de build, publicação, SSH, pull ou recriação fazem o job falhar.

Para verificar no servidor:

```sh
cd ~/openmusic
docker compose -f docker-compose.server.yml ps content-scraping
docker compose -f docker-compose.server.yml logs --tail=100 content-scraping
docker compose -f docker-compose.server.yml ps main-api
docker compose -f docker-compose.server.yml logs --tail=100 main-api
```

### Rollback

As tags `sha-<commit>` permanecem referências específicas para reverter. No servidor, substitua `<commit-anterior>` pela tag desejada. Para reverter o scraping:

```sh
cd ~/openmusic
CONTENT_SCRAPING_IMAGE=ghcr.io/muryllomonteiro/openmusic-contentscraping:sha-<commit-anterior> docker compose -f docker-compose.server.yml pull content-scraping
CONTENT_SCRAPING_IMAGE=ghcr.io/muryllomonteiro/openmusic-contentscraping:sha-<commit-anterior> docker compose -f docker-compose.server.yml up -d --no-build --no-deps content-scraping
```

Para reverter a MainAPI, use:

```sh
MAIN_API_IMAGE=ghcr.io/muryllomonteiro/openmusic-main-api:sha-<commit-anterior> docker compose -f docker-compose.server.yml pull main-api
MAIN_API_IMAGE=ghcr.io/muryllomonteiro/openmusic-main-api:sha-<commit-anterior> docker compose -f docker-compose.server.yml up -d --no-build --no-deps main-api
```

O MySQL e os dados permanecem externos aos containers. Nenhum dos deploys toca em `MainAPI/.env` ou reinicia o outro serviço.
