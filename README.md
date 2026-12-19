# Shopp3 - API Vitrine Local 🛍️

Aplicação full-stack containerizada com **Docker Compose** para conectar moradores ao comércio local.

---

## 👥 Integrante
- Walter Camargo Neto

---

## 🏗️ Arquitetura (3 Containers)
Os serviços rodam em uma rede bridge isolada (`shopp3_net`) e se comunicam pelo DNS interno do Docker:

| Serviço | Container | Tecnologia | Porta |
| :--- | :--- | :--- | :--- |
| **db** | `shopp3_db` | MySQL 8.0 (volume `mysql_data`) | `3306` (interna) |
| **backend** | `shopp3_backend` | FastAPI + SQLAlchemy + PyMySQL | `8000` |
| **frontend** | `shopp3_frontend` | Next.js | `3000` |

> O `backend` utiliza `DATABASE_URL` via variável de ambiente para conectar ao MySQL (`db:3306`) e mantém fallback local para SQLite caso executado fora do Docker.

---

## 🚀 Como Executar com Docker (Recomendado)

### 1. Clonar o repositório
```bash
git clone https://github.com/WC-Neto/Shopp3.git
cd Shopp3