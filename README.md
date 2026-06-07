# Bookstore API - QA Interview Service

A RESTful API service designed for QA Engineer technical interviews. This service contains intentional bugs and corner cases for candidates to discover through automated testing.

## Quick Start (Local)

### Using Docker Compose

```bash
docker compose up -d
```

The API will be available at `http://localhost:8080`.

### Building from Source

```bash
go build -o main .
./main
```

## Deploy to Render.com (Free)

Render provides free hosting for both the API and PostgreSQL database.

### Step-by-step:

1. **Push this project to a GitHub repository**

2. **Go to [render.com](https://render.com)** and sign up / log in

3. **Create a New Blueprint Instance:**
   - Click **"New +"** → **"Blueprint"**
   - Connect your GitHub repo
   - Render will detect `render.yaml` automatically
   - Click **"Apply"**

4. **That's it.** Render will:
   - Create a free PostgreSQL database
   - Build and deploy the Go API
   - Set all environment variables automatically
   - Provide you with a public URL like `https://bookstore-api-xxxx.onrender.com`

### Pushing to DockerHub

```bash
docker build -t yourusername/bookstore-api:latest .
docker push yourusername/bookstore-api:latest
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST | `/api/v1/books` | Create a new book |
| GET | `/api/v1/books` | List books (paginated) |
| GET | `/api/v1/books/:id` | Get book by ID |
| PUT | `/api/v1/books/:id` | Update a book |
| DELETE | `/api/v1/books/:id` | Delete a book |
| GET | `/api/v1/books/search?q=` | Search books |
| POST | `/api/v1/books/:id/reviews` | Add a review |
| GET | `/api/v1/books/:id/reviews` | Get book reviews |
| POST | `/api/v1/orders` | Create an order |
| GET | `/api/v1/orders/:id` | Get order by ID |

## Database

- **Type:** PostgreSQL
- **Local credentials:**
  - Host: `localhost` (or `postgres` inside Docker network)
  - Port: `5432`
  - User: `postgres`
  - Password: `postgres`
  - Database: `bookstore`

## Interview Materials

- **PDF Documentation:** `docs/Bookstore_API_QA_Interview.pdf`
- **Postman Collection:** `postman/bookstore-api.postman_collection.json`

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | — | Full connection string (takes precedence) |
| `DB_HOST` | `localhost` | Database host |
| `DB_PORT` | `5432` | Database port |
| `DB_USER` | `postgres` | Database user |
| `DB_PASSWORD` | `postgres` | Database password |
| `DB_NAME` | `bookstore` | Database name |
| `DB_SSL_MODE` | `disable` | SSL mode (`require` for Render) |
| `PORT` | `8080` | Server port |

## Stopping the Service (Local)

```bash
docker compose down -v
```
