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
