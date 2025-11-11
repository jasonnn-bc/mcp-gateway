# MCP-GATEWAY
A lightweight gateway that centralizes access to multiple MCP servers.

## 📖 Overview
MCP-Gateway is a **proof of concept** designed to act as a unified entry point for applications that need to interact with multiple MCP servers.  
Instead of binding each application directly to a specific MCP server, all traffic passes through this gateway.  
Schema :
```
┌─────────────────────────────────────┐     ┌──────────────────────────────────────────────────────┐
│          BEFORE: Chaos              │     │    AFTER: MCP Gateway & Registry                     │
├─────────────────────────────────────┤     ├──────────────────────────────────────────────────────┤
│                                     │     │                                                      │
│  Developer 1 ──┬──► MCP Server A    │     │  Developer 1 ──┐                  ┌─ MCP Server A    │
│                ├──► MCP Server B    │     │                │                  ├─ MCP Server B    │
│                └──► MCP Server C    │     │  Developer 2 ──┼──► MCP Gateway   │                  │
│                                     │     │                │    & Registry ───┼─ MCP Server C    │
│  Developer 2 ──┬──► MCP Server A    │ ──► │  AI Agent 1 ───┘         │        │                  │
│                ├──► MCP Server D    │     │                          │        ├─ AI Agent 1      │
│                └──► MCP Server E    │     │  AI Agent 2 ──────────────┤        ├─ AI Agent 2     │
│                                     │     │                          │        │                  │
│  AI Agent 1 ───┬──► MCP Server B    │     │  AI Agent 3 ──────────────┘        └─ AI Agent 3     │
│                ├──► MCP Server C    │     │                                                      │
│                └──► MCP Server F    │     │              Single Connection Point                 │
│                                     │     │                                                      │
│  ❌ Multiple connections per user   │     │         ✅ One gateway for all                       │
│  ❌ No centralized control          │     │         ✅ Unified server & agent access             │
│  ❌ Credential sprawl               │     │         ✅ Unified governance & audit trails         │
└─────────────────────────────────────┘     └──────────────────────────────────────────────────────┘
```
It is containerized with **Docker**, making deployment simple and portable.  
New MCP servers can be easily added and managed, providing flexibility and scalability for testing and development environments.

## 🐳 Docker Installation

To run the project using Docker, follow these steps:

### 1. **Build the base image**  
First, build a base image that includes all required libraries. This image installs dependencies listed in `requirements.txt`.

```bash
docker build -t fastapi-mcp .
```

### 2. **Start application**
Before running the container, add your mcp servers in `mcp_servers.yml` file :
```yml
servers:
  - id: mcp-overpass
    url: http://mcp-overpass:5000/mcp
    description: Serveur MCP spécialisé dans les requêtes overpass osm3s
    protocol: sse
```
⚠️ Important: In the URL, the IP address or domain name must correspond to the container itself. Therefore, all MCP servers and the MCP-Gateway must be in the same Docker network to communicate properly.

Then, use Docker Compose to build and run the application container. This step uses a separate Dockerfile that copies the contents of the `app/` directory into `/app` inside the container :
```bash
docker compose up --build
```
⚠️ **Important** : All MCP servers must be in the same Docker network as the MCP-Gateway. In our case, the network is network-mcp :
```yml
    networks:
      - network-mcp
    
networks:
  network-mcp:
    external: true
```
## ⚙️ Requirements

Make sure you have the following installed:

- 🐳 Docker: Tested with version 28.5.1

- 📦 Docker Compose: Tested with version v2.40.2

## 🧪 Testing MCP Gateway
Once the container is running, you can test the gateway this way :
### Swagger UI
Visit [Swagger Interface](http://localhost:49994/docs) to access the swagger interface :

![Swagger UI](.screenshots/swagger.png)

Test `api/v1/list` endpoint to check tour servers :

![list endpoint](.screenshots/list_endpoint.png)

**Result** : mcp-overpass is available but not fake-mcp. Check status key.

## 🔒 Security Limitations

Be aware of the following limitations when using MCP servers through the gateway:

- 🚫 No authentication : Currently, any application can send requests to any MCP server without identity verification.

- ⚠️ LLM output control : If the LLM invokes sensitive tools, an attacker could trigger critical actions. Outputs must be validated.

- 🎛️ Granular permissions missing : Applications should only be allowed to query specific MCP servers. The gateway must enforce these restrictions.

- 🔐 No encryption : Without TLS/HTTPS, communications can be intercepted or modified.

- 📜 No logging/monitoring : Malicious usage may go undetected without proper audit logs.

- 📉 No rate limiting : Servers are vulnerable to denial-of-service attacks if requests are not throttled.

- 🔑 No secret management : API keys or tokens must be stored securely; otherwise, they can be leaked.

- 🕒 No patch/update mechanism : Outdated MCP servers may contain known vulnerabilities if not maintained.