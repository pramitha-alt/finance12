FROM python:3.12-slim

WORKDIR /app

COPY finance_env.py baseline_agent.py openenv.yaml ./

RUN pip install numpy gymnasium pydantic

CMD ["python", "baseline_agent.py"]
