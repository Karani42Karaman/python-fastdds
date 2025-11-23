FROM ubuntu:22.04

# Gerekli sistem bağımlılıklarını güncelle ve kur (C++ örnekleri için) ve CA sertifikalarını güncelle
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    wget \
    libasio-dev \
    libssl-dev \
    libxml2-dev \
    libtinyxml2-dev \
    ca-certificates \
    python3 \
    python3-pip \
    python3-dev \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# CMake'in daha yeni bir sürümünü manuel olarak kur
ENV CMAKE_VERSION=3.27.7
RUN wget https://github.com/Kitware/CMake/releases/download/v${CMAKE_VERSION}/cmake-${CMAKE_VERSION}-linux-x86_64.tar.gz && \
    tar -xzf cmake-${CMAKE_VERSION}-linux-x86_64.tar.gz && \
    mv cmake-${CMAKE_VERSION}-linux-x86_64 /opt/cmake && \
    rm cmake-${CMAKE_VERSION}-linux-x86_64.tar.gz
ENV PATH="/opt/cmake/bin:${PATH}"

WORKDIR /root/fastdds_ws

# Fast CDR Kaynak Kodunu İndir ve Derle
RUN git clone https://github.com/eProsima/Fast-CDR.git -b v1.1.0 --depth 1 && \
    mkdir -p Fast-CDR/build && \
    cd Fast-CDR/build && \
    cmake .. && \
    cmake --build . && \
    cmake --install .

# foonathan/memory Kaynak Kodunu İndir ve Derle
RUN git clone https://github.com/foonathan/memory.git --depth 1 foonathan_memory && \
    mkdir -p foonathan_memory/build && \
    cd foonathan_memory/build && \
    cmake .. && \
    cmake --build . && \
    cmake --install .

# Fast DDS Kaynak Kodunu İndir ve Derle (C++ kütüphaneleri ve örnekleri için)
RUN git clone https://github.com/eProsima/Fast-DDS.git -b v2.13.0 --depth 1 && \
    mkdir -p Fast-DDS/build && \
    cd Fast-DDS/build && \
    cmake .. -DTHIRDPARTY_ASIO=ON -DTHIRDPARTY_TINYXML2=ON -DCOMPILE_EXAMPLES=ON && \
    cmake --build . && \
    cmake --install .

# Ortam değişkenlerini ayarla
ENV LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH
ENV FASTRTPS_HOME=/usr/local
ENV PATH="/opt/cmake/bin:/usr/local/bin:$PATH"

CMD ["sleep", "infinity"]