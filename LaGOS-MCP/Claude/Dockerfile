FROM python:3.12-slim
WORKDIR /app
COPY LaGOS-Common ./LaGOS-Common
COPY LaGOS-MCP/Claude ./LaGOS-MCP/Claude
RUN pip install --no-cache-dir -r LaGOS-MCP/Claude/requirements.txt
ENV LAEGNA_CACHE_DIR=/tmp/laegna-cache
EXPOSE 10000
CMD ["python", "LaGOS-MCP/Claude/server.py"]
