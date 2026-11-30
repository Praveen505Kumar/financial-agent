# Financial Analysis Agent

> An intelligent financial assistant powered by LangGraph, Strands Agent, and AWS Bedrock with MCP integration.

![Thought Process](frontend/public/thought_process.svg)

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [MCP Servers](#mcp-servers)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Disclaimer](#disclaimer)

## Overview

The Financial Analysis Agent is an AI assistant for financial questions, analysis, and document generation. It pairs LangGraph's structured workflow with the Strands Agent framework and AWS Bedrock language models. It can analyze financial data, pull stock quotes and news, generate professional reports with charts, and help with financial research.

The project has two parts:

- **Frontend**: a Next.js chat interface with a live "thought process" panel.
- **Backend**: a Python (FastAPI) service that runs the LangGraph workflow, calls Bedrock, and talks to MCP tool servers.

## Key Features

**Financial domain expertise**
- Analyze financial requirements, stock data, and market trends
- Real-time stock quotes and historical data analysis
- Financial reports, summaries, and investment insights

**Document generation**
- Word documents with structured formatting
- Financial analysis reports with embedded matplotlib charts
- PDF generation
- Secure download system with automatic cleanup

**AI architecture**
- LangGraph for workflow and reasoning control, Strands Agent for tool orchestration
- AWS Bedrock models (Claude Haiku 5.5 and others)
- Streaming responses with a real-time, buffered view of the agent's reasoning

**Modular MCP integration**
- Add or remove Model Context Protocol (MCP) servers from the UI
- Built-in servers for financial analysis, stock market data, web news, and Word/PDF generation

**User interface**
- Chat interface for natural-language questions
- Thought process panel showing agent reasoning as it happens
- Download buttons for generated documents
- MCP server management dialog
- Light and dark themes

## Architecture

```
┌─────────────────┐    HTTP / streaming    ┌──────────────────────────────┐
│  Next.js (UI)   │ ─────────────────────► │  Python backend (FastAPI)    │
│  localhost:3000 │ ◄───────────────────── │  LangGraph + Strands Agent   │
└─────────────────┘                        └──────────┬───────────────────┘
                                                      │
                                   ┌──────────────────┴──────────────────┐
                                   ▼                                     ▼
                          ┌─────────────────┐                  ┌───────────────────┐
                          │  AWS Bedrock    │                  │  MCP tool servers │
                          │  (LLM inference)│                  │  (stocks, news,   │
                          └─────────────────┘                  │   docs, analysis) │
                                                               └───────────────────┘
```

### Agent workflow

The agent follows a ReAct (Reasoning + Action) loop:

1. The user sends a financial question from the chat UI.
2. LangGraph structures the reasoning about how to approach it.
3. The agent decides which tools it needs.
4. It calls the matching MCP tools through a standard protocol.
5. It processes the results, returning to reasoning as needed.
6. It streams the answer (and any generated files) back to the user.

### Why LangGraph?

- **Modular development**: break complex financial reasoning into manageable nodes
- **Structured control flow**: direct how the agent approaches different kinds of questions
- **Recursive processing**: loop until the answer is satisfactory

## Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | Next.js, React, TypeScript, Tailwind CSS, shadcn/ui |
| Backend | Python, FastAPI, LangGraph, Strands Agent |
| LLM | AWS Bedrock (`bedrock-runtime` via boto3) |
| Tools | Model Context Protocol (MCP) servers |
| Python tooling | [uv](https://docs.astral.sh/uv/) |

## Getting Started

### Prerequisites

- **Node.js** 18.18+ (20+ recommended)
- **Python** 3.10+ (developed on 3.13)
- **[uv](https://docs.astral.sh/uv/)** for Python dependency management
- **AWS account** with Amazon Bedrock access and model access enabled for the models you plan to use
- **AWS credentials** available to the backend (see [AWS credentials](#aws-credentials))

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Praveen505Kumar/financial-agent.git
   cd financial-agent
   ```

2. Install the Python backend dependencies:

   ```bash
   cd py-backend
   uv sync
   cd ..
   ```

3. Install the frontend dependencies:

   ```bash
   npm install
   ```

### AWS credentials

The backend creates a Bedrock client with boto3, so it uses the standard AWS credential chain. Use any one of:

- Environment variables: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` (and `AWS_SESSION_TOKEN` if temporary)
- A named profile in `~/.aws/credentials` or `~/.aws/config` (set `AWS_PROFILE`)
- AWS IAM Identity Center (SSO): run `aws sso login`
- Console login: run `aws login` (requires the CRT extra, see [Troubleshooting](#troubleshooting))

Also set the region you want to use, for example `AWS_REGION=us-east-1`, and make sure the model you use is enabled for that region in the Bedrock console.

## Usage

1. Start both the frontend and backend in development mode:

   ```bash
   npm run dev
   ```

2. Open [http://localhost:3000](http://localhost:3000).

3. Ask a financial question in the chat, for example:
   - "Show me the last 6 months of price history for AAPL and chart it."
   - "Summarize recent news and sentiment for NVIDIA."
   - "Create a Word report comparing the key ratios of MSFT and GOOGL."

4. Watch the thought process panel to follow the agent's reasoning, and use the download buttons for generated documents.

![Stock Prices](frontend/public/reliance_analysis.png)
![Financial Search](frontend/public/reliance_analysis.png)
![Visualization](frontend/public/visualization.png)

## MCP Servers

The agent's capabilities come from MCP servers. Out of the box it includes:

| Server | Purpose |
| --- | --- |
| Financial Analysis | Ratio analysis, trend evaluation, financial statement analysis |
| Stock Market | Real-time quotes, historical data, technical indicators |
| Web News | Financial news aggregation and sentiment analysis |
| Word Generator | Professional Word documents with charts |
| PDF Generator | PDF document generation |

### Adding a server

1. Click the settings icon in the UI.
2. Enter a server name and hostname in the **MCP Server Settings** dialog.
3. Click **Add and Test Server** to validate the connection.

![MCP Settings](frontend/public/mcp_settings.png)

## Project Structure

```
financial-agent/
├── app/                  # Next.js app directory (pages and API routes)
│   └── api/financial/    # API routes that proxy to the Python backend
├── components/           # React components
├── hooks/                # Custom React hooks
├── lib/                  # Shared utility functions
├── services/             # Frontend service layer
├── types/                # TypeScript type definitions
├── utils/                # Frontend utilities
├── frontend/public/               # Static assets and screenshots
├── config.ts             # App configuration
├── constants.ts          # Shared constants
├── py-backend/           # Python backend (FastAPI)
│   ├── app/
│   │   ├── libs/
│   │   │   ├── graph.py  # LangGraph workflow execution
│   │   │   └── utils.py  # Bedrock client creation and caching
│   │   └── ...           # Routers and other backend code
│   ├── pyproject.toml    # Backend project and dependencies
│   └── uv.lock           # Locked backend dependencies
└── README.md
```

## Troubleshooting

### `Missing Dependency: Using the login credential provider requires an additional dependency`

The backend found AWS credentials created by `aws login`, and boto3 needs the AWS Common Runtime to use them. Install the extra in the backend environment:

```bash
cd py-backend
uv add "botocore[crt]"
# or, with pip inside the venv:
pip install "botocore[crt]"
```

Then restart the backend. Alternatively, switch to a different credential source (SSO, access keys, or an IAM role).

### `Route ... used params.session_id. params is a Promise and must be unwrapped`

Since Next.js 15, `params` in route handlers, pages, and layouts is a Promise. Await it before use:

```ts
export async function GET(
  req: NextRequest,
  { params }: { params: Promise<{ session_id: string }> }
) {
  const { session_id } = await params;
  // ...
}
```

In client components, use `React.use(params)` instead. To migrate a whole codebase automatically:

```bash
npx @next/codemod@latest next-async-request-api .
```

### Bedrock `AccessDeniedException` or model not found

Confirm that model access is enabled for your account in the Bedrock console, that the model ID is valid for your region, and that your credentials have `bedrock:InvokeModel` (and streaming) permissions.

### Expired AWS session

If requests start failing with credential errors after working earlier, refresh your session with `aws sso login` or `aws login`.

## Disclaimer

This project is for educational and research purposes. Output from the agent is not financial, investment, or legal advice. Verify any figures independently before making decisions.