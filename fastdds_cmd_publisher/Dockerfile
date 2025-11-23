FROM ubuntu:22.04

# Gerekli sistem bağımlılıklarını güncelle ve kur (C++ örnekleri için) ve CA sertifikalarını güncelle
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    git \
    wget \
    libasio-dev \
    libssl-dev \
    libxml2-dev \
    libtinyxml2-dev \
    ca-certificates \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /root/fastdds_ws

# Fast CDR Kaynak Kodunu İndir ve Derle
RUN git clone https://github.com/eProsima/Fast-CDR.git  --depth 1 && \
    mkdir -p Fast-CDR/build && \
    cd Fast-CDR/build && \
    cmake .. && \
    cmake --build . && \
    cmake --install .

# foonathan/memory Kaynak Kodunu İndir ve Derle (Fast DDS'ten önce kuruyoruz)
# 'v0.6.2' yerine 'v0.6.1' etiketini kullanıyoruz
RUN git clone https://github.com/foonathan/memory.git  --depth 1 foonathan_memory && \
    mkdir -p foonathan_memory/build && \
    cd foonathan_memory/build && \
    cmake .. && \
    cmake --build . && \
    cmake --install .

# Fast DDS Kaynak Kodunu İndir ve Derle (Örnekleri de derle)
RUN git clone https://github.com/eProsima/Fast-DDS.git --depth 1 && \
    mkdir -p Fast-DDS/build && \
    cd Fast-DDS/build && \
    cmake .. -DTHIRDPARTY_ASIO=ON -DTHIRDPARTY_TINYXML2=ON -DCOMPILE_EXAMPLES=ON && \
    cmake --build . && \
    cmake --install .

# Ortam değişkenlerini ayarla
ENV LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH
ENV FASTRTPS_HOME=/usr/local
ENV PATH="/usr/local/bin:$PATH"

CMD ["sleep", "infinity"]