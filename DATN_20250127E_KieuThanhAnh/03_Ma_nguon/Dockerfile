FROM python:3.12-slim
WORKDIR /app/03_Ma_nguon
ENV PYTHONPATH=/app/03_Ma_nguon/src PYTHONDONTWRITEBYTECODE=1
RUN pip install --no-cache-dir PyYAML==6.0.3
COPY src/ src/
COPY config/ config/
COPY phuc_vu.py xem_ket_qua.py giao_dien.html ./
USER 65534:65534
CMD ["python", "phuc_vu.py", "--host", "0.0.0.0", "--port", "8765"]
