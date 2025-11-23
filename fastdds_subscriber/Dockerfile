FROM python:3.9-slim-bullseye

# Gerekli sistem bağımlılıklarını güncelle ve kur (PyPI paketleri için gerekli C kütüphaneleri)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libasio-dev \
    libssl-dev \
    libxml2-dev \
    libtinyxml2-dev \
    ca-certificates \
    python3-setuptools \
    python3-dev \
    # CMake ve git burada gerekli değilse kaldırın
    # git \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# C++ derleme adımlarını kaldırıyoruz. Python için sadece pip install kullanacağız.
# Eski CMake kurulumu, Fast-CDR, foonathan/memory, Fast-DDS derleme adımları burada artık YOK.
# WORKDIR /root/fastdds_ws satırı da burada olmayacak.

# eprosima-fastdds-python'ı PyPI'dan kur
RUN pip install --no-cache-dir eprosima-fastdds-python --break-system-packages

WORKDIR /app

COPY subscriber.py .

CMD ["python3", "subscriber.py"]