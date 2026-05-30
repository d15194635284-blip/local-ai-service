\# Local AI Agent Service



基于 Ollama + FastAPI 的本地 AI 对话服务，无需 GPU，普通电脑即可运行。



\## 技术栈

\- Ollama (qwen2.5:1.5b)

\- FastAPI

\- Uvicorn



\## 快速启动

1\. 安装 Ollama 并下载模型：`ollama run qwen2.5:1.5b`

2\. 安装 Python 依赖：`pip install fastapi uvicorn requests`

3\. 运行服务：`uvicorn main:app --host 0.0.0.0 --port 3000`

4\. 请求示例：

&#x20;  ```bash

&#x20;  curl -X POST http://127.0.0.1:3000/ask -H "Content-Type: application/json" -d '{"prompt":"你好"}'

##运行截图

![服务启动](startup.png)
![测试接口](test.png)