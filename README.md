# DailyTaskManager MCP Server

A simple **Model Context Protocol (MCP)** server built with **Python** and **FastMCP** that allows **Claude Desktop** to manage daily tasks using a local **SQLite database**.

This project demonstrates how to build a **custom MCP server** with tools such as:

* Add tasks
* List tasks
* View completed tasks
* View pending tasks
* Mark tasks as completed
* Remove tasks

---

# Features

| Tool                 | Description                       |
| -------------------- | --------------------------------- |
| `addTask`            | Add a new task                    |
| `listAllTasks`       | Show all tasks                    |
| `listPendingTasks`   | Show tasks that are still pending |
| `listCompletedTasks` | Show completed tasks              |
| `completeTask`       | Mark a task as completed          |
| `removeTask`         | Delete a task                     |

Tasks are stored locally using **SQLite**.

---

# Project Structure

```
DailyTaskManager
│
├── main.py        # MCP server implementation
├── tasks.db       # SQLite database (auto-created)
└── README.md
```

---

# Requirements

* Python 3.10+
* Claude Desktop
* uv (Python package manager)

Install **uv**:

```bash
pip install uv
```

---

# Setup Instructions

## 1. Clone the repository

```bash
git clone <your-repo-url>
cd DailyTaskManager
```

---

## 2. Create virtual environment

```bash
uv venv
```

Activate the environment (Windows):

```bash
.venv\Scripts\activate
```

---

## 3. Install dependencies

```bash
uv pip install fastmcp
```

---

# Using the MCP Server with Claude Desktop

You can connect the MCP server to Claude Desktop in **two ways**.

---

# Method 1 — Using FastMCP Install Command (Recommended)

FastMCP provides a command that automatically updates the Claude configuration.

Run this inside your project directory:

```bash
uv run fastmcp install claude-desktop main.py
```

This command will automatically update the Claude config file and register your MCP server.

After running the command:

1. Restart **Claude Desktop**
2. Claude will automatically start the MCP server when needed.

---

# Method 2 — Manual Configuration (Using Config File)

If the automatic command does not work, you can manually add the MCP server.

---

## 1. Locate Claude config

Windows:

```
C:\Users\<username>\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude
```

Open or create the file:

```
claude_desktop_config.json
```

---

## 2. Add MCP server configuration

Example configuration:

```json
{
  "mcpServers": {
    "DailyTaskManager": {
      "command": "C:\\Users\\<username>\\AppData\\Local\\Programs\\Python\\Python313\\python.exe",
      "args": [
        "E:\\MCP\\DailyTaskManager\\main.py"
      ]
    }
  }
}
```

Replace the paths with your **Python installation path** and **project path**.

---

## 3. Restart Claude Desktop

Close and reopen **Claude Desktop** so it loads the MCP server.

---

# Example Usage

After setup, you can ask Claude things like:

Add a task:

```
Add a task called "Buy groceries" with high priority
```

Show pending tasks:

```
Show all my pending tasks
```

Mark task as completed:

```
Mark task 3 as completed
```

Remove a task:

```
Delete task 2
```

Claude will automatically call the MCP tools from your server.

---

# Database

SQLite database file:

```
tasks.db
```

Table schema:

```
tasks
--------------------------------
id        INTEGER (Primary Key)
name      TEXT
status    TEXT
priority  TEXT
```

---

# Learning Purpose

This project demonstrates:

* Building an MCP server using **FastMCP**
* Integrating custom tools with **Claude Desktop**
* Using **SQLite** for persistent storage
* Designing practical MCP tools for everyday task management

