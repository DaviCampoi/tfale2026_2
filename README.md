# TF04 - E-commerce com Load Balancer Avançado

## Aluno
- **Nome:** Davi Campoi  
- **RA:** 6324300
- **Curso:** Análise e Desenvolvimento de Sistemas  

## Arquitetura do Sistema
O projeto implementa um sistema de e-commerce com alta disponibilidade e balanceamento de carga usando **Nginx** como load balancer.  

- **Nginx:** Load balancer com SSL, rate limiting e health checks  
- **Backend:** 3 instâncias da API Flask para alta disponibilidade  
- **Frontend:** Loja virtual estática  
- **Admin:** Painel administrativo  
- **Monitoramento:** Endpoint `/nginx-status` com métricas do Nginx  

---

## Funcionalidades Implementadas ✅
- **Load balancing com algoritmo `least_conn`**  
- **Health checks automáticos** para cada backend  
- **Failover transparente** caso uma instância falhe  
- **SSL/TLS** com certificado self-signed  
- **Rate limiting** configurado para proteção  
- **Logs detalhados** com informações do upstream  
- **Compressão Gzip** para melhorar performance  
- **Virtual hosts** configurados para frontend, admin e API  

---

## Estrutura de Pastas

TF04/
├── README.md
├── docker-compose.yml
├── nginx/
│ ├── nginx.conf
│ ├── ssl/
│ │ ├── cert.pem
│ │ └── key.pem
│ └── conf.d/
│ ├── load-balancer.conf
│ └── ssl.conf
├── frontend/
│ ├── Dockerfile
│ ├── index.html
│ ├── produtos.html
│ ├── carrinho.html
│ └── css/style.css
├── backend/
│ ├── Dockerfile
│ ├── app.py
│ ├── requirements.txt
│ └── config.py
├── admin/
│ ├── Dockerfile
│ ├── dashboard.html
│ └── css/admin.css
└── docs/
├── nginx-config.md
└── load-balancing.md


---

## Como Executar

### Pré-requisitos
- Docker e Docker Compose instalados
- WSL 2 (se estiver no Windows)
- Git configurado com token de acesso, se o repositório for privado

### Passos
1. Clone o repositório:


git clone https://github.com/DaviCampoi/tfale2026_2.git
cd tfale2026_2
Gerar certificados SSL (self-signed):
./scripts/generate-ssl.sh
Subir todos os serviços:
docker compose up -d --build
Verificar containers ativos:
docker ps
Endpoints
Frontend: http://localhost/
API: http://localhost/api/
Admin: http://localhost/admin/dashboard.html
Status Nginx: http://localhost:8080/nginx-status
Health check: http://localhost/health
Testes de Load Balancing

Para testar a distribuição de carga entre os backends:

for i in {1..10}; do curl -s http://localhost/api/info | grep instance_id; done

Para simular falha de uma instância:

docker stop backend1
curl http://localhost/api/info
Monitoramento
Logs detalhados:
docker compose logs nginx
Métricas do Nginx: http://localhost:8080/nginx-status
Health checks automáticos a cada 30 segundos
