# Treinamento API REST

Repositório dedicado ao treinamento e aprofundamento no desenvolvimento de APIs RESTful com Java e Spring Boot.  
Aqui são praticados e consolidados conceitos avançados de arquitetura, boas práticas, testes e padrões profissionais.

## Objetivo

Servir como um laboratório vivo para:
- Estudo contínuo de Spring Boot 3+
- Aplicação de padrões de projeto
- Implementação de features típicas de APIs corporativas
- Experimentação de novas bibliotecas e abordagens

## Tecnologias Principais

- Java 17+
- Spring Boot 3.x
- Spring Data JPA (Hibernate)
- Spring Validation
- Spring Security (em branches específicas)
- Lombok
- Maven
- H2 Database (dev) / PostgreSQL (prod)
- Flyway Migrations
- SpringDoc OpenAPI (Swagger)
- JUnit 5 + Mockito + Spring Test
- ModelMapper / MapStruct

## Funcionalidades Implementadas

- CRUD completo com boas práticas
- Paginação, ordenação e filtros avançados
- Validação robusta com Bean Validation
- Tratamento global de exceções
- Responses padronizados (envelope)
- Documentação automática com OpenAPI 3
- Testes unitários e de integração
- Arquitetura em camadas bem definida
- Profiles de ambiente (dev/prod)
- Migrations com Flyway
- CORS configurável
- Logging estruturado

## Estrutura do Projeto

```plaintext
src/
└── main/
    ├── java/br/com/treinamento/
    │   ├── controller/      → Endpoints REST
    │   ├── service/         → Regras de negócio
    │   ├── repository/      → Interfaces JPA
    │   ├── model/
    │   │   ├── entity/      → Entidades JPA
    │   │   └── dto/         → Data Transfer Objects
    │   ├── exception/       → Exceções customizadas
    │   ├── config/          → Configurações (Swagger, Security, etc.)
    │   └── TreinamentoApiRestApplication.java
    └── resources/
        ├── application.yml
        ├── application-dev.yml
        ├── application-prod.yml
        └── db/migration/        → Scripts Flyway (V1__, V2__, etc.)
Como Executar
Bash# 1. Clonar o repositório
git clone https://github.com/Diego-deBrito/Treinamento_API_REST.git

# 2. Entrar na pasta
cd Treinamento_API_REST

# 3. Executar (perfil padrão - dev com H2)
./mvnw spring-boot:run

# Ou com perfil específico
./mvnw spring, spring-boot:run -Dspring-boot.run.profiles=prod
Aplicação disponível em: http://localhost:8080
Swagger UI: http://localhost:8080/swagger-ui.html
OpenAPI JSON: http://localhost:8080/v3/api-docs
Executar Testes
Bash./mvnw test
Branches

main → Código estável e funcional
develop → Desenvolvimento ativo
feature/* → Novas funcionalidades
study/* → Experimentos e provas de conceito

Contribuição
Contribuições são bem-vindas!
Abra uma issue ou pull request com:

Sugestões de melhoria
Correções
Novas funcionalidades para estudo
Exemplos de padrões interessantes

Licença
Este projeto é apenas para fins educacionais.
Fique à vontade para usar, copzk, modificar e estudar o código como preferir.
