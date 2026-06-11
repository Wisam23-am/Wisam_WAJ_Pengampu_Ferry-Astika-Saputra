## **DOCKER-INTRO Docker dan Instalasi WORKSHOP ADMIN JARINGAN** 

NAMA: AQILA WISAM MADANI MA’MURRIE NRP : 3124600041 

KELAS : D4 IT B KELOMPOK : 2 TANGGAL PRAKTIKUM : 2 MEI 2026 DOSEN : Dr Ferry Astika Saputra ST, M.Sc 

## **POLITEKNIK ELEKTRONIKA NEGERI SURABAYA** 

**2025/2026** 

## **MODUL 1: Docker dan Instalasi LANGKAH PRAKTIKUM** 

## **Langkah 0: Persiapan Environment** 

Pastikan VM/Host sudah terkoneksi internet untuk download image dari Docker Hub. 

## # Cek koneksi internet 

ping -c 3 google.com 

## # Update package list 

sudo apt update && sudo apt upgrade -y Langkah 1: Instalasi Docker Engine di Ubuntu 22.04 1.1 Hapus versi lama (jika ada) # Hapus package Docker versi lama yang mungkin terinstal sudo apt remove -y docker docker-engine docker.io containerd runc 2>/dev/null 1.2 Instal dependensi sudo apt install -y \ ca-certificates \ curl \ gnupg \ lsb-release 1.3 Tambahkan Docker GPG key dan repository # Buat direktori keyrings sudo install -m 0755 -d /etc/apt/keyrings 

## # Download GPG key Docker 

curl -fsSL https://download.docker.com/linux/ubuntu/gpg | \ sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg 

sudo chmod a+r /etc/apt/keyrings/docker.gpg 

## # Tambahkan repository Docker 

echo \ 

"deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \ https://download.docker.com/linux/ubuntu \ $(lsb_release -cs) stable" | \ sudo tee /etc/apt/sources.list.d/docker.list > /dev/null 1.4 Instal Docker Engine sudo apt update 

sudo apt install -y \ docker-ce \ docker-ce-cli \ containerd.io \ docker-buildx-plugin \ docker-compose-plugin 1.5 Konfigurasi user non-root # Tambahkan user saat ini ke group docker sudo usermod -aG docker $USER 

## # Aktifkan group baru (atau logout/login) 

newgrp docker 1.6 Verifikasi instalasi # Cek versi Docker 

docker version 

# Cek info Docker Engine docker info 

# Pastikan service berjalan sudo systemctl status docker 

# Test container pertama docker run hello-world Expected output docker run hello-world: 

Hello from Docker! This message shows that your installation appears to be working correctly. 

… 

## **Langkah 2: Instalasi Docker Desktop di Windows 10/11** 

Catatan: Langkah ini dilakukan di laptop/PC Windows sebagai referensi. Praktikum utama menggunakan Ubuntu. 

## 2.1 Aktifkan WSL2 

Buka PowerShell sebagai Administrator: 

## # Aktifkan WSL 

wsl --install 

# Set WSL2 sebagai default 

wsl --set-default-version 2 

## # Verifikasi 

wsl --list --verbose 

Restart komputer jika diminta. 

2.2 Download dan Instal Docker Desktop Buka https://www.docker.com/products/docker-desktop/ Download Docker Desktop for Windows Jalankan installer, centang "Use WSL 2 instead of Hyper-V" 

Klik Install → tunggu selesai → Restart jika diminta 

## 2.3 Konfigurasi Docker Desktop 

Buka Docker Desktop dari Start Menu 

Masuk ke Settings → General → pastikan "Use the WSL 2 based engine" aktif Masuk ke Settings → Resources → WSL Integration → aktifkan distro yang diinginkan 

## 2.4 Verifikasi dari PowerShell / WSL Terminal 

# Dari PowerShell 

docker version 

docker run hello-world 

# Dari WSL terminal (Ubuntu) 

docker version 

## docker run hello-world 

## **Langkah 3: Operasi Dasar Docker Image** 

## 3.1 Pull image dari Docker Hub 

# Pull image nginx versi latest docker pull nginx 

## # Pull image nginx versi spesifik docker pull nginx:1.26 

# Pull image Ubuntu 22.04 

docker pull ubuntu:22.04 

## # Pull image Alpine (sangat ringan, ~7MB) docker pull alpine:3.20 

## 3.2 Manajemen image 

## # List semua image lokal docker images 

## # List dengan format custom 

## docker images --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}" 

## # Inspect detail image 

## docker image inspect nginx 

## # Lihat history layer sebuah image docker image history nginx 

# Hapus image docker rmi alpine:3.20 

## # Hapus semua image yang tidak digunakan docker image prune -a 

## **Langkah 4: Menjalankan dan Mengelola Container** 

## 4.1 Menjalankan container dasar 

# Jalankan container nginx (foreground — tekan Ctrl+C untuk stop) docker run nginx 

## # Jalankan nginx di background (detached mode) 

## docker run -d --name web-server nginx 

# Jalankan nginx dengan port mapping (host:container) docker run -d --name web-public -p 8080:80 nginx 

Buka browser ke http://localhost:8080 → akan tampil halaman default Nginx. 

## 4.2 Container interaktif 

# Jalankan Ubuntu container dengan bash interaktif 

docker run -it --name ubuntu-test ubuntu:22.04 /bin/bash 

## # Di dalam container: 

cat /etc/os-release 

apt update && apt install -y curl 

curl http://web-server    # akses container lain (jika di network sama) exit                       # keluar (container akan stop) 

## 4.3 Monitoring container 

# List container yang sedang berjalan 

docker ps 

# List SEMUA container (termasuk stopped) docker ps -a 

## # Lihat log container 

docker logs web-server docker logs -f web-server    # follow (real-time) docker logs --tail 20 web-server  # 20 baris terakhir 

# Lihat resource usage (CPU, Memory, I/O) 

docker stats 

# Lihat detail container 

docker inspect web-server 

4.4 Interaksi dengan container berjalan 

# Eksekusi perintah di container yang sedang berjalan docker exec web-server cat /etc/nginx/nginx.conf 

# Masuk ke shell container yang sedang berjalan docker exec -it web-server /bin/bash 

# Copy file dari host ke container docker cp index.html web-server:/usr/share/nginx/html/index.html 

# Copy file dari container ke host docker cp web-server:/etc/nginx/nginx.conf ./nginx.conf 

4.5 Lifecycle management # Stop container docker stop web-server 

# Start container yang sudah di-stop docker start web-server 

# Restart container docker restart web-server 

# Kill container (force stop — SIGKILL) docker kill web-server 

# Hapus container (harus dalam keadaan stopped) docker stop web-server && docker rm web-server 

# Hapus container secara paksa (meskipun masih running) docker rm -f web-server 

# Hapus SEMUA stopped container docker container prune 

## **Langkah 5: Membuat Custom Image dengan Dockerfile** 

5.1 Buat project directory mkdir -p ~/docker-lab/custom-web && cd ~/docker-lab/custom-web 5.2 Buat halaman web 

cat > index.html << 'EOF' <!DOCTYPE html> <html lang="id"> <head> <meta charset="UTF-8"> <title>Docker Lab - PENS</title> <style> 

body { font-family: Arial, sans-serif; text-align: center; padding: 50px; 

background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; } .container { background: rgba(255,255,255,0.1); border-radius: 15px; padding: 40px; max-width: 600px; margin: 0 auto; } h1 { font-size: 2.5em; } .info { background: rgba(0,0,0,0.2); padding: 15px; border-radius: 8px; margin-top: 20px; text-align: left; } </style> </head> <body> <div class="container"> <h1>🐳 Docker Lab PENS</h1> <p>Container berhasil berjalan!</p> <div class="info"> <p><strong>Hostname:</strong> <span id="host"></span></p> <p><strong>Server:</strong> Nginx on Docker</p> <p><strong>Praktikum:</strong> Modul 1 — Instalasi Docker</p> </div> </div> <script> document.getElementById('host').textContent = location.hostname; </script> </body> </html> EOF 

5.3 Buat Dockerfile cat > Dockerfile << 'EOF' # Gunakan base image nginx versi stabil FROM nginx:1.26-alpine 

# Metadata LABEL maintainer="admin@pens.ac.id" LABEL description="Custom Nginx untuk praktikum Docker PENS" LABEL version="1.0" 

# Hapus halaman default dan ganti dengan halaman custom RUN rm -rf /usr/share/nginx/html/* COPY index.html /usr/share/nginx/html/index.html 

# Expose port 80 EXPOSE 80 

# Command default (inherited dari base image, tapi kita tulis eksplisit) CMD ["nginx", "-g", "daemon off;"] EOF 

5.4 Build dan jalankan # Build image (titik di akhir = build context = direktori saat ini) docker build -t pens-web:1.0 . 

# Verifikasi image berhasil dibuat docker images | grep pens-web 

# Jalankan container dari image custom 

docker run -d --name pens-app -p 9090:80 pens-web:1.0 

# Test 

curl http://localhost:9090 Buka browser ke http://localhost:9090 

## 5.5 Lihat layer image 

# Bandingkan layer antara base image dan custom image docker image history nginx:1.26-alpine docker image history pens-web:1.0 

**Langkah 6: Docker System Cleanup** 

# Lihat disk usage Docker docker system df 

# Lihat detail disk usage docker system df -v 

# Hapus semua resource yang tidak digunakan (container, image, network, cache) docker system prune -a 

# Konfirmasi dengan -f (force, tanpa prompt) docker system prune -a -f 

## **PERTANYAAN** 

## **Pre-Lab (jawab sebelum praktikum)** 

1. Sebutkan minimal 3 perbedaan antara Virtual Machine dan Container. 

   - a. Arsitektur 

   - Virtual Machine (VM): menjalankan OS lengkap (guest OS) di atas hypervisor 

   - Container: berbagi kernel OS host (tidak punya OS sendiri) 

   - b. Resource & ukuran 

   - VM: berat (GB), butuh RAM & storage besar 

   - Container: ringan (MB), efisien resource 

   - c. Waktu startup 

   - VM: lama (detik–menit) 

   - Container: sangat cepat (milidetik–detik) 

   - d. Isolasi 

   - VM: isolasi penuh (lebih secure) 

   - Container: isolasi level proses (lebih ringan tapi sedikit kurang ketat) 

2. Apa fungsi dari containerd dan runc dalam arsitektur Docker? containerd 

   - Mengelola lifecycle container (create, start, stop) 

   - Mengatur image, storage, dan networking 

   - Bertindak sebagai “middle layer” antara Docker dan runtime 

runc 

- Runtime low-level yang benar-benar menjalankan container 

- Menggunakan fitur Linux seperti: 

   - namespaces (isolasi) 

   - cgroups (limit resource) 

3. Mengapa Docker membutuhkan kernel Linux? Bagaimana Docker Desktop di Windows mengatasi hal ini? 

Karena Docker menggunakan fitur Linux: 

- Namespaces → isolasi proses 

- cgroups → manajemen resource 

- Union filesystem → layered image 

Docker Desktop mengatasinya dengan: 

   - Menjalankan Linux kernel di dalam VM ringan (WSL2) ● Jadi:Windows → WSL2 → Linux kernel → Docker 

4. Apa keuntungan layered filesystem pada Docker Image? 

   - Efisiensi storage → layer yang sama tidak diduplikasi 

   - Caching build cepat → tidak build ulang dari awal 

   - Reusability → bisa pakai base image yang sama 

   - Distribusi cepat → hanya layer baru yang dikirim 

5. Jelaskan perbedaan antara docker run dan docker exec. docker run 

   - Membuat + menjalankan container baru 

   - Digunakan pertama kali 

   - Contoh: docker run -d nginx 

docker exec 

- Menjalankan perintah di container yang sudah berjalan 

- Tidak membuat container baru 

- Contoh: docker exec -it web-server bash 

## **Post-Lab (jawab setelah praktikum)** 

1. Bandingkan output docker image history nginx dengan docker image history pens-web:1.0. Layer mana saja yang di-share? 

Saat menjalankan docker image history, image pens-web:1.0 memiliki layer tambahan di bagian atas, sedangkan layer di bawahnya sama dengan nginx:1.26-alpine sebagai base image. 

Layer yang di-share adalah seluruh layer dari base image, seperti: 

- OS Alpine 

- Instalasi Nginx 

- Konfigurasi default 

Sedangkan layer yang berbeda hanya: 

- RUN rm -rf /usr/share/nginx/html/* 

- COPY index.html ... 

Karena layer bersifat read-only dan dapat digunakan bersama, Docker tidak 

menduplikasi data. Akibatnya, ukuran pens-web:1.0 hanya sedikit lebih besar dari nginx. 

2. Apa yang terjadi pada data di dalam container setelah container dihapus dengan docker rm? Bagaimana solusinya? 

Data yang disimpan di dalam container akan hilang permanen setelah container dihapus dengan docker rm. Hal ini karena data berada di writable layer yang bersifat sementara (ephemeral). 

Solusi agar data tetap tersimpan: 

   - Docker Volume = data disimpan terpisah dari container 

   - Bind Mount = data disimpan langsung di filesystem host 

3. Jelaskan perbedaan antara EXPOSE di Dockerfile dan flag -p pada docker run. Apakah EXPOSE cukup untuk membuat port dapat diakses dari host? 

   - EXPOSE (di Dockerfile) 

Hanya sebagai informasi bahwa container menggunakan port tertentu. Tidak membuka akses ke luar. 

- -p (saat docker run) Digunakan untuk membuka port ke host, sehingga bisa diakses dari luar (browser, dll). 

## Kesimpulan: 

EXPOSE saja tidak cukup, harus menggunakan -p agar port bisa diakses. 

4. Mengapa menggunakan tag spesifik (misal nginx:1.26) lebih baik daripada nginx:latest untuk production? 

   - **l** atest 

Selalu mengambil versi terbaru → berisiko berubah tanpa disadari 

- Tag spesifik (contoh: nginx:1.26) 

Versi tetap = lebih stabil dan konsisten 

Keuntungan tag spesifik: 

   - Reproducible (hasil selalu sama) 

   - Mudah rollback 

   - Lebih aman untuk production 

5. Berapa ukuran image alpine:3.20 dibanding ubuntu:22.04? Apa trade-off menggunakan Alpine? 

   - **Alpine** : ± 7–8 MB 

   - **Ubuntu** : ± 70–80 MB 

Keuntungan Alpine: 

- Ukuran kecil 

- Lebih ringan dan cepat 

Kekurangan Alpine: 

- Menggunakan _musl libc_ (bukan glibc) → beberapa aplikasi tidak kompatibel 

- Tools terbatas 

- Lebih sulit untuk debugging 

Kesimpulan: 

- Alpine cocok untuk production (ringan & efisien) 

- Ubuntu lebih cocok untuk development (lebih lengkap & mudah digunakan) 

## **DOCKER-INTRO Docker Service, Volume & Mount Point WORKSHOP ADMIN JARINGAN** 

NAMA: AQILA WISAM MADANI MA’MURRIE NRP : 3124600041 KELAS : D4 IT B KELOMPOK : 2 TANGGAL PRAKTIKUM : 3 MEI 2026 DOSEN : Dr Ferry Astika Saputra ST, M.Sc 

## **POLITEKNIK ELEKTRONIKA NEGERI SURABAYA** 

**2025/2026** 

## **MODUL 2: Docker Service, Volume & Mount Point LANGKAH PRAKTIKUM** 

## **Langkah 1: Docker Network** 

1.1 Eksplorasi network default 

# List semua network Docker 

docker network ls 

# Inspect network bridge default 

docker network inspect bridge 

1.2 Buat user-defined bridge network 

docker network create --driver bridge --subnet 172.20.0.0/16 lab-net 

## # Verifikasi 

## docker network ls 

docker network inspect lab-net 

## 1.3 Test DNS resolution antar container 

# Jalankan 2 container di network yang sama 

docker run -d --name server-a --network lab-net nginx:alpine docker run -d --name server-b --network lab-net nginx:alpine 

# Test DNS — container bisa saling resolve by nama docker exec server-a ping -c 3 server-b docker exec server-b ping -c 3 server-a 

## # Bandingkan: default bridge TIDAK bisa resolve nama 

docker run -d --name server-c nginx:alpine docker run -d --name server-d nginx:alpine docker exec server-c ping -c 3 server-d   # GAGAL! 

## # Cleanup 

docker rm -f server-a server-b server-c server-d 

## **Langkah 2: Docker Volume** 

2.1 Buat dan kelola volume 

docker volume create data-vol 

docker volume ls 

docker volume inspect data-vol 

## 2.2 Gunakan volume di container 

# Container penulis — tulis timestamp ke volume setiap 5 detik 

docker run -d --name writer \ 

- -v data-vol:/app/data \ 

alpine:3.20 sh -c "while true; do date >> /app/data/log.txt; sleep 5; done" 

# Tunggu 15 detik, lalu baca dari container BERBEDA sleep 15 

docker run --rm -v data-vol:/data alpine:3.20 cat /data/log.txt 

## 2.3 Volume persist setelah container dihapus 

docker rm -f writer 

## # Data masih ada! 

docker run --rm -v data-vol:/data alpine:3.20 cat /data/log.txt 

## 2.4 Backup dan restore volume 

## # BACKUP 

docker run --rm \ 

- -v data-vol:/source:ro \ 

- -v $(pwd):/backup \ 

alpine:3.20 tar czf /backup/data-vol-backup.tar.gz -C /source . 

## # RESTORE ke volume baru 

docker volume create data-vol-restored 

docker run --rm \ 

- -v data-vol-restored:/target \ 

- -v $(pwd):/backup:ro \ 

alpine:3.20 tar xzf /backup/data-vol-backup.tar.gz -C /target 

## # Verifikasi 

## docker run --rm -v data-vol-restored:/data alpine:3.20 cat /data/log.txt 

## **Langkah 3: Bind Mount** 

3.1 Buat project 

mkdir -p ~/docker-lab/web-dev/html && cd ~/docker-lab/web-dev 

cat > html/index.html << 'EOF' <html> <body> <h1>Hello dari Bind Mount!</h1> <p>Timestamp: VERSI-1</p> </body> </html> EOF 

3.2 Jalankan container dengan bind mount docker run -d --name dev-server \ -p 8080:80 \ -v $(pwd)/html:/usr/share/nginx/html:ro \ nginx:alpine 

3.3 Test live-reload curl http://localhost:8080 

# Edit file di HOST → langsung terlihat di container tanpa restart! sed -i 's/VERSI-1/VERSI-2 (diedit live)/' html/index.html curl http://localhost:8080 

docker rm -f dev-server 

## **Langkah 4: tmpfs Mount** 

docker run -d --name tmpfs-demo \ --tmpfs /app/cache:size=64m \ alpine:3.20 sh -c "echo 'secret-data' > /app/cache/token.txt && sleep 3600" 

## # Baca data 

docker exec tmpfs-demo cat /app/cache/token.txt 

# Stop & start → data HILANG 

docker stop tmpfs-demo && docker start tmpfs-demo docker exec tmpfs-demo cat /app/cache/token.txt   # File tidak ada! 

## docker rm -f tmpfs-demo 

## **Langkah 5: Aplikasi Multi-Container dengan Docker Compose** 

5.1 Buat project structure 

mkdir -p ~/docker-lab/compose-app/{html,app} && cd ~/docker-lab/compose-app 5.2 Buat halaman Nginx 

cat > html/index.html << 'EOF' 

<!DOCTYPE html> 

<html lang="id"> <head> 

<meta charset="UTF-8"><title>Docker Compose Lab</title> 

<style> 

body { font-family: sans-serif; max-width: 700px; margin: 40px auto; padding: 20px; } .card { background: white; border-radius: 10px; padding: 25px; 

box-shadow: 0 2px 10px rgba(0,0,0,0.1); margin-bottom: 20px; } #result { background: #263238; color: #80CBC4; padding: 15px; border-radius: 8px; font-family: monospace; white-space: pre-wrap; } </style> 

</head> <body> <div class="card"> <h1>🐳 Docker Compose Lab</h1> 

<p>Nginx → Flask → PostgreSQL</p> <button onclick="fetchData()">Cek Koneksi Backend</button> <div id="result">Klik tombol untuk test...</div> 

</div> <script> async function fetchData() { try { const r = await fetch('/api/health'); document.getElementById('result').textContent = JSON.stringify(await r.json(), null, 

2); 

} catch(e) { document.getElementById('result').textContent = 'Error: ' + e.message; } } </script> </body></html> EOF 

5.3 Buat Flask app + Dockerfile cat > app/requirements.txt << 'EOF' flask==3.1.* psycopg2-binary==2.9.* EOF cat > app/app.py << 'PYEOF' import os, socket, datetime from flask import Flask, jsonify import psycopg2 app = Flask(__name__) @app.route("/api/health") def health(): result = {"status": "ok", "hostname": socket.gethostname(), "timestamp": datetime.datetime.now().isoformat()} try: conn = psycopg2.connect( host=os.environ.get("DB_HOST", "db"), dbname=os.environ.get("DB_NAME", "labdb"), user=os.environ.get("DB_USER", "labuser"), password=os.environ.get("DB_PASS", "labpass123")) cur = conn.cursor() cur.execute("SELECT version();") result["database"] = cur.fetchone()[0] result["db_status"] = "connected" cur.close(); conn.close() except Exception as e: result["db_status"] = f"error: {e}" return jsonify(result) if __name__ == "__main__": app.run(host="0.0.0.0", port=5000) PYEOF cat > app/Dockerfile << 'EOF' FROM python:3.11-slim WORKDIR /app COPY requirements.txt . RUN pip install --no-cache-dir -r requirements.txt COPY app.py . EXPOSE 5000 CMD ["python", "app.py"] EOF 5.4 Buat Nginx config cat > nginx.conf << 'EOF' server { listen 80; location / { 

root /usr/share/nginx/html; index index.html; } location /api/ { proxy_pass http://app:5000; proxy_set_header Host $host; proxy_set_header X-Real-IP $remote_addr; } } EOF 5.5 Buat docker-compose.yml cat > docker-compose.yml << 'EOF' services: web: image: nginx:alpine container_name: lab-web ports: - "8080:80" volumes: - ./html:/usr/share/nginx/html:ro - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro networks: - frontend depends_on: - app restart: unless-stopped 

app: build: ./app container_name: lab-app environment: - DB_HOST=db - DB_NAME=labdb - DB_USER=labuser - DB_PASS=labpass123 networks: - frontend - backend depends_on: db: condition: service_healthy restart: unless-stopped 

db: image: postgres:16-alpine container_name: lab-db environment: POSTGRES_DB: labdb POSTGRES_USER: labuser POSTGRES_PASSWORD: labpass123 

volumes: - pg-data:/var/lib/postgresql/data networks: - backend healthcheck: test: ["CMD-SHELL", "pg_isready -U labuser -d labdb"] interval: 5s timeout: 5s retries: 5 restart: unless-stopped 

volumes: pg-data: 

networks: frontend: backend: EOF 

5.6 Jalankan dan verifikasi # Build dan start docker compose up --build -d 

# Cek status docker compose ps 

## # Test 

curl http://localhost:8080 curl http://localhost:8080/api/health | python3 -m json.tool 

## # Cek network dan volume 

docker network ls docker volume ls 

## # Lifecycle 

docker compose logs -f          # follow log 

**==> picture [233 x 12] intentionally omitted <==**

**----- Start of picture text -----**<br>
docker compose stop             # stop semua<br>**----- End of picture text -----**<br>


docker compose start            # start kembali 

docker compose down             # stop + hapus container/network (volume tetap) :~/docker-La mpose-app$ docker compose down Container lLab-web Container lLab-app Container lLab-db Network compose-app_backend Network compose-app_frontend docker compose down -v          # HATI-HATI: hapus termasuk volume! 

## **PERTANYAAN** 

## **Pre-Lab** 

1. Apa perbedaan default bridge dan user-defined bridge network? 

      - Default bridge 

         - Dibuat otomatis oleh Docker 

         - Komunikasi antar container pakai IP address 

         - Tidak ada DNS otomatis 

      - User-defined bridge 

         - Dibuat manual (docker network create) 

         - Bisa komunikasi pakai nama container (DNS) 

         - Lebih aman dan terisolasi 

2. Kapan menggunakan Volume vs Bind Mount vs tmpfs? 

      - Gunakan Volume ketika data perlu persisten dan dikelola sepenuhnya oleh Docker — paling cocok untuk database (PostgreSQL, MySQL), file upload aplikasi, dan data yang perlu dibagi antar container. Docker yang mengurus lokasi penyimpanannya di /var/lib/docker/volumes/ sehingga portabel dan aman dari perubahan struktur direktori host. 

      - Gunakan Bind Mount ketika perlu sinkronisasi dua arah antara host dan container secara real-time — paling cocok untuk development (live-reload source code), inject file konfigurasi custom, atau ketika lokasi file di host sudah ditentukan dan harus tetap di sana. 

      - Gunakan tmpfs ketika data bersifat sementara dan sensitif — misalnya token sesi, secret, atau cache yang tidak boleh tersimpan ke disk. tmpfs menyimpan data di RAM sehingga otomatis hilang saat container stop, menjamin tidak ada jejak di storage. 

3. Apa yang terjadi pada named volume saat docker compose down? Bagaimana jika pakai flag -v? 

   - Saat menjalankan docker compose down tanpa flag, named volume tetap utuh dan tidak dihapus. Docker hanya menghentikan dan menghapus container serta network yang dibuat Compose, tetapi volume sengaja dibiarkan agar data persisten tidak hilang secara tidak sengaja. Ini berarti saat docker compose up kembali dijalankan, container baru akan menemukan data yang sama persis seperti sebelumnya. 

Sebaliknya, docker compose down -v akan menghapus named volume secara permanen bersama container dan network. Ini berguna saat ingin reset total environment (misalnya mengulangi dari awal atau membersihkan data test), namun harus digunakan dengan hati-hati di environment production karena data tidak bisa dipulihkan kecuali ada backup. 

4. Apa fungsi depends_on dan healthcheck di docker-compose.yml? depends_on mendefinisikan urutan pembuatan dan start container — Docker Compose akan memastikan service yang menjadi dependency di-start lebih dulu sebelum service yang bergantung padanya. Namun secara default depends_on hanya menunggu container berstatus running, bukan benar-benar siap menerima koneksi. 

Di sinilah healthcheck berperan: ia mendefinisikan perintah yang dijalankan secara berkala untuk mengecek apakah service benar-benar siap (misalnya pg_isready untuk PostgreSQL). Dengan kombinasi depends_on + condition: service_healthy, Compose akan menunggu sampai healthcheck container dependency lulus sebelum memulai container berikutnya. Tanpa kombinasi ini, Flask bisa mencoba konek ke PostgreSQL sebelum database selesai inisialisasi, mengakibatkan error koneksi di awal. 

5. Mengapa user-defined bridge bisa DNS resolve nama container, sedangkan default bridge tidak? 

Docker menyertakan embedded DNS server (berjalan di 127.0.0.11) yang hanya aktif untuk user-defined network. Setiap container yang bergabung ke user-defined bridge secara otomatis mendaftarkan nama container-nya ke DNS server tersebut. Ketika sebuah container melakukan query hostname nama-container, request diteruskan ke 127.0.0.11 dan dijawab dengan IP container yang dimaksud. 

Default bridge tidak menggunakan mekanisme ini karena alasan historis dan backward compatibility — ia menggunakan pendekatan lama yang hanya mengandalkan entri /etc/hosts yang ditulis secara statis saat container dibuat, sehingga tidak mendukung dynamic name resolution. Oleh karena itu, untuk semua aplikasi multi-container modern, selalu gunakan user-defined bridge agar service bisa saling memanggil cukup dengan nama container. 

## **Post-Lab** 

1. Jalankan docker network inspect lab-frontend. Sebutkan container dan IP masing-masing. 

2. Hapus container lab-db lalu docker compose up -d lagi. Apakah data PostgreSQL masih ada? Mengapa? 

Data PostgreSQL masih ada setelah container dihapus dan docker compose up -d dijalankan kembali. Alasannya adalah data PostgreSQL disimpan di named volume pg-data yang dipetakan ke /var/lib/postgresql/data di dalam container. Ketika container lab-db dihapus dengan docker rm atau docker compose down (tanpa -v), volume pg-data tidak ikut dihapus — ia tetap berada di host di bawah /var/lib/docker/volumes/. Saat container baru dibuat ulang, ia me-mount volume yang sama dan menemukan data yang sudah ada, sehingga PostgreSQL tidak menjalankan inisialisasi ulang dan semua data tabel tetap utuh. 

3. Tunjukkan perbedaan output docker inspect untuk mount type volume vs bind. Pada named volume, bagian "Mounts" di output docker inspect akan terlihat seperti: 

json { "Type": "volume", "Name": "pg-data", "Source": "/var/lib/docker/volumes/compose-app_pg-data/_data", "Destination": "/var/lib/postgresql/data", "Driver": "local", "Mode": "z", "RW": true } 

Pada bind mount, outputnya berbeda — field Type bernilai "bind", Name kosong, dan Source menunjuk langsung ke path absolut di filesystem host: json 

{ "Type": "bind", "Source": "/home/user/docker-lab/compose-app/html", "Destination": "/usr/share/nginx/html", "Mode": "ro", "RW": false } 

Perbedaan kunci: volume dikelola Docker (Source di bawah /var/lib/docker/), sedangkan bind mount Source-nya adalah path yang ditentukan pengguna di host. Flag RW: false pada bind mount menunjukkan mount bersifat read-only karena menggunakan opsi :ro. 

4. Jelaskan alur request dari browser → Nginx → Flask → PostgreSQL. Alur sederhana: 

      1. Browser → Nginx 

      2. Nginx → Flask 

      3. Flask → PostgreSQL 

      4. PostgreSQL → Flask 

      5. Flask → Nginx → Browser 

5. Bandingkan ukuran image yang digunakan stack ini. Mana terbesar dan mengapa? 

      - PostgreSQL → paling besar 

      - Flask → sedang 

   - Nginx → paling kecil 

   - Alasan: 

      - PostgreSQL banyak fitur & library 

      - Flask butuh runtime Python 

      - Nginx hanya web server ringan 

## **DOCKER-INTRO Web Service di Docker — Apache & Nginx WORKSHOP ADMIN JARINGAN** 

NAMA: AQILA WISAM MADANI MA’MURRIE NRP : 3124600041 KELAS : D4 IT B KELOMPOK : 2 TANGGAL PRAKTIKUM : 3 MEI 2026 DOSEN : Dr Ferry Astika Saputra ST, M.Sc 

## **POLITEKNIK ELEKTRONIKA NEGERI SURABAYA** 

**2025/2026** 

## **MODUL 3 : Web Service di Docker — Apache & Nginx LANGKAH PRAKTIKUM** 

## **Langkah 0: Persiapan Project** 

mkdir -p 

~/docker-lab/web-service/{apache/{sites,html-site1,html-site2},nginx,flask,certs,logs} cd ~/docker-lab/web-service 

## **Langkah 1: Konfigurasi Apache2 dengan Virtual Host** 

1.1 Buat halaman web untuk dua virtual host # Site 1: Company Profile cat > apache/html-site1/index.html << 'EOF' 

<!DOCTYPE html> <html lang="id"> <head><meta charset="UTF-8"><title>Site 1 - Company</title> <style>body{font-family:sans-serif;text-align:center;padding:50px;background:#1a237e; color:white;} 

.box{background:rgba(255,255,255,0.1);padding:30px;border-radius:12px;max-width:50 0px;margin:0 auto;}</style> </head> <body><div class="box"> <h1>🏢 Site 1 — Company Profile</h1> <p>Virtual Host: <strong>site1.lab</strong></p> <p>Server: Apache httpd di Docker</p> </div></body></html> EOF 

# Site 2: Blog cat > apache/html-site2/index.html << 'EOF' <!DOCTYPE html> <html lang="id"> <head><meta charset="UTF-8"><title>Site 2 - Blog</title> <style>body{font-family:sans-serif;text-align:center;padding:50px;background:#1b5e20; color:white;} 

.box{background:rgba(255,255,255,0.1);padding:30px;border-radius:12px;max-width:50 0px;margin:0 auto;}</style> </head> <body><div class="box"> <h1>📝 Site 2 — Blog</h1> <p>Virtual Host: <strong>site2.lab</strong></p> <p>Server: Apache httpd di Docker</p> </div></body></html> EOF 

## 1.2 Buat konfigurasi Apache Virtual Host 

cat > apache/sites/vhosts.conf << 'EOF' 

# ============================================ 

## # Apache Virtual Host Configuration (Docker) 

# ============================================ 

# --- Site 1: site1.lab --- 

<VirtualHost *:80> ServerName site1.lab ServerAlias www.site1.lab 

DocumentRoot /usr/local/apache2/htdocs/site1 

<Directory /usr/local/apache2/htdocs/site1> AllowOverride None Require all granted </Directory> 

# Per-site logging 

ErrorLog /var/log/apache2/site1-error.log CustomLog /var/log/apache2/site1-access.log combined </VirtualHost> 

# --- Site 2: site2.lab --- 

<VirtualHost *:80> 

ServerName site2.lab ServerAlias www.site2.lab 

DocumentRoot /usr/local/apache2/htdocs/site2 

<Directory /usr/local/apache2/htdocs/site2> AllowOverride None Require all granted </Directory> 

ErrorLog /var/log/apache2/site2-error.log 

CustomLog /var/log/apache2/site2-access.log combined </VirtualHost> 

EOF 

## 1.3 Buat Dockerfile Apache 

cat > apache/Dockerfile << 'EOF' FROM httpd:2.4-alpine 

## # Aktifkan module yang dibutuhkan 

RUN sed -i \ 

- -e 's/#LoadModule vhost_alias_module/LoadModule vhost_alias_module/' \ 

- -e 's/#LoadModule rewrite_module/LoadModule rewrite_module/' \ 

- /usr/local/apache2/conf/httpd.conf 

## # Include virtual host config 

RUN echo "Include conf/extra/vhosts.conf" >> /usr/local/apache2/conf/httpd.conf 

## # Buat direktori log 

RUN mkdir -p /var/log/apache2 

## # Copy virtual host config 

COPY sites/vhosts.conf /usr/local/apache2/conf/extra/vhosts.conf 

## # Copy site files 

COPY html-site1/ /usr/local/apache2/htdocs/site1/ 

COPY html-site2/ /usr/local/apache2/htdocs/site2/ 

EXPOSE 80 

## EOF 

## **Langkah 2: Generate Self-Signed SSL Certificate** 

# Generate SSL certificate untuk *.lab (wildcard) openssl req -x509 -nodes -days 365 \ 

-newkey rsa:2048 \ 

- -keyout certs/server.key \ 

- -out certs/server.crt \ 

- -subj "/C=ID/ST=Jawa Timur/L=Surabaya/O=PENS Lab/CN=*.lab" \ -addext "subjectAltName=DNS:*.lab,DNS:site1.lab,DNS:site2.lab,DNS:app.lab" 

## # Verifikasi certificate 

openssl x509 -in certs/server.crt -noout -text | head -20 

ls -la certs/ 

## **Langkah 3: Konfigurasi Nginx sebagai Reverse Proxy + SSL Termination** 

cat > nginx/default.conf << 'EOF' 

# ============================================ 

# Nginx Reverse Proxy + SSL Configuration 

# ============================================ 

# --- Upstream definitions --upstream apache_backend { server apache-web:80; } upstream flask_backend { server flask-app:5000; } # --- HTTP: Redirect ke HTTPS --server { listen 80; server_name site1.lab site2.lab app.lab; return 301 https://$host$request_uri; } # --- HTTPS: site1.lab → Apache --server { listen 443 ssl; 

server_name site1.lab; 

ssl_certificate     /etc/nginx/certs/server.crt; ssl_certificate_key /etc/nginx/certs/server.key; ssl_protocols       TLSv1.2 TLSv1.3; 

location / { 

proxy_pass http://apache_backend; proxy_set_header Host $host; proxy_set_header X-Real-IP $remote_addr; proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for; proxy_set_header X-Forwarded-Proto $scheme; } 

access_log /var/log/nginx/site1-access.log; error_log  /var/log/nginx/site1-error.log; } 

# --- HTTPS: site2.lab → Apache --server { listen 443 ssl; server_name site2.lab; 

ssl_certificate     /etc/nginx/certs/server.crt; ssl_certificate_key /etc/nginx/certs/server.key; ssl_protocols       TLSv1.2 TLSv1.3; 

location / { proxy_pass http://apache_backend; proxy_set_header Host $host; proxy_set_header X-Real-IP $remote_addr; proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for; proxy_set_header X-Forwarded-Proto $scheme; } access_log /var/log/nginx/site2-access.log; error_log  /var/log/nginx/site2-error.log; } 

# --- HTTPS: app.lab → Flask --server { listen 443 ssl; server_name app.lab; ssl_certificate     /etc/nginx/certs/server.crt; ssl_certificate_key /etc/nginx/certs/server.key; ssl_protocols       TLSv1.2 TLSv1.3; 

location / { proxy_pass http://flask_backend; 

proxy_set_header Host $host; proxy_set_header X-Real-IP $remote_addr; proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for; proxy_set_header X-Forwarded-Proto $scheme; } 

access_log /var/log/nginx/app-access.log; error_log  /var/log/nginx/app-error.log; } # --- Default: catch-all --server { listen 80 default_server; listen 443 ssl default_server; 

ssl_certificate     /etc/nginx/certs/server.crt; ssl_certificate_key /etc/nginx/certs/server.key; 

return 444; } EOF 

## **Langkah 4: Buat Flask Backend App** 

cat > flask/requirements.txt << 'EOF' flask==3.1.* psycopg2-binary==2.9.* EOF 

cat > flask/app.py << 'PYEOF' import os, socket, datetime from flask import Flask, jsonify, request import psycopg2 

app = Flask(__name__) 

def get_db(): return psycopg2.connect( host=os.environ.get("DB_HOST", "db"), dbname=os.environ.get("DB_NAME", "labdb"), user=os.environ.get("DB_USER", "labuser"), password=os.environ.get("DB_PASS", "labpass123")) 

@app.route("/") def index(): return jsonify({ "service": "Flask Backend API", "hostname": socket.gethostname(), "timestamp": datetime.datetime.now().isoformat(), "client_ip": request.headers.get("X-Real-IP", request.remote_addr), "proto": request.headers.get("X-Forwarded-Proto", "http") }) @app.route("/api/health") def health(): result = {"status": "ok", "database": "unknown"} try: conn = get_db() cur = conn.cursor() cur.execute("SELECT version();") result["database"] = cur.fetchone()[0] result["db_status"] = "connected" cur.close(); conn.close() except Exception as e: result["db_status"] = f"error: {e}" return jsonify(result) @app.route("/api/visitors", methods=["POST"]) def add_visitor(): try: conn = get_db(); cur = conn.cursor() cur.execute(""" CREATE TABLE IF NOT EXISTS visitors ( id SERIAL PRIMARY KEY, name VARCHAR(100), visited_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP )""") name = request.json.get("name", "anonymous") cur.execute("INSERT INTO visitors (name) VALUES (%s) RETURNING id, visited_at", (name,)) row = cur.fetchone() conn.commit(); cur.close(); conn.close() return jsonify({"id": row[0], "name": name, "visited_at": str(row[1])}), 201 except Exception as e: return jsonify({"error": str(e)}), 500 @app.route("/api/visitors", methods=["GET"]) def get_visitors(): try: conn = get_db(); cur = conn.cursor() cur.execute("SELECT id, name, visited_at FROM visitors ORDER BY id DESC LIMIT 20") rows = [{"id": r[0], "name": r[1], "visited_at": str(r[2])} for r in cur.fetchall()] 

cur.close(); conn.close() return jsonify(rows) except Exception as e: return jsonify({"error": str(e)}), 500 if __name__ == "__main__": app.run(host="0.0.0.0", port=5000) PYEOF cat > flask/Dockerfile << 'EOF' FROM python:3.11-slim WORKDIR /app COPY requirements.txt . RUN pip install --no-cache-dir -r requirements.txt COPY app.py . EXPOSE 5000 CMD ["python", "app.py"] EOF 

**Langkah 5: Buat Docker Compose** cat > docker-compose.yml << 'EOF' services: # --- Nginx Reverse Proxy + SSL Termination --proxy: image: nginx:alpine container_name: nginx-proxy ports: - "8080:80" - "8443:443" volumes: - ./nginx/default.conf:/etc/nginx/conf.d/default.conf:ro - ./certs:/etc/nginx/certs:ro - nginx-logs:/var/log/nginx networks: - web-net depends_on: - apache-web - flask-app restart: unless-stopped # --- Apache Web Server (Virtual Hosts) --apache-web: build: ./apache container_name: apache-web volumes: - apache-logs:/var/log/apache2 networks: - web-net restart: unless-stopped 

# --- Flask Backend API --flask-app: build: ./flask container_name: flask-app environment: - DB_HOST=db - DB_NAME=labdb - DB_USER=labuser - DB_PASS=labpass123 networks: - web-net - db-net depends_on: db: condition: service_healthy restart: unless-stopped # --- PostgreSQL Database --db: image: postgres:16-alpine container_name: postgres-db environment: POSTGRES_DB: labdb POSTGRES_USER: labuser POSTGRES_PASSWORD: labpass123 volumes: - pg-data:/var/lib/postgresql/data networks: - db-net healthcheck: test: ["CMD-SHELL", "pg_isready -U labuser -d labdb"] interval: 5s timeout: 5s retries: 5 restart: unless-stopped volumes: pg-data: nginx-logs: apache-logs: networks: web-net: db-net: EOF 

**Langkah 6: Deploy dan Testing** 6.1 Tambahkan DNS lokal # Tambahkan entry ke /etc/hosts echo "127.0.0.1  site1.lab site2.lab app.lab" | sudo tee -a /etc/hosts 

## 6.2 Build dan jalankan 

docker compose up --build -d docker compose ps 

6.3 Test Virtual Host Apache via Nginx Proxy 

# Test HTTP → HTTPS redirect 

curl -I http://site1.lab:8080 

# Test Site 1 (Apache via Nginx proxy, skip SSL verify) curl -k https://site1.lab:8443 

# Harus tampil: "Site 1 — Company Profile" 

## # Test Site 2 

curl -k https://site2.lab:8443 

# Harus tampil: "Site 2 — Blog" 

## # Test Flask API 

curl -k https://app.lab:8443 curl -k https://app.lab:8443/api/health | python3 -m json.tool 

## 6.4 Test API CRUD 

## # Tambah visitor 

curl -k -X POST https://app.lab:8443/api/visitors \ 

- -H "Content-Type: application/json" \ 

- -d '{"name": "Mahasiswa PENS"}' 

## # Lihat daftar visitor 

curl -k https://app.lab:8443/api/visitors | python3 -m json.tool 

## 6.5 Cek SSL Certificate 

## # Lihat detail certificate 

echo | openssl s_client -connect site1.lab:8443 -servername site1.lab 2>/dev/null | \ openssl x509 -noout -subject -issuer -dates 

## 6.6 Analisis Log 

## # Log Nginx 

docker exec nginx-proxy cat /var/log/nginx/site1-access.log docker exec nginx-proxy cat /var/log/nginx/app-access.log 

## # Log Apache 

docker exec apache-web cat /var/log/apache2/site1-access.log 

## # Atau akses via volume 

docker run --rm -v $(docker compose config --volumes | head -1):/logs alpine ls /logs 

## **PERTANYAAN** 

## **Pre-Lab** 

1. Apa keuntungan menjalankan web server di container dibandingkan langsung di host? 

Menjalankan web server di container memberikan beberapa keuntungan dibanding instalasi langsung di host. 

   - Pertama, isolasi konfigurasi setiap project memiliki konfigurasi Nginx atau Apache sendiri tanpa saling mengganggu, berbeda dengan instalasi di host yang berbagi satu file konfigurasi global. 

   - Kedua, reproducibility environment yang sama persis bisa dijalankan di laptop developer, staging, maupun production hanya dengan satu perintah docker compose up, menghilangkan masalah "works on my machine". 

   - Ketiga, kemudahan versi bisa menjalankan Apache 2.4 dan Nginx secara bersamaan di host yang sama tanpa konflik dependensi. 

   - Keempat, portabilitas seluruh konfigurasi, virtual host, dan SSL certificate bisa di-commit ke repository dan dibawa ke server manapun. 

   - Kelima, cleanup bersih menghapus container tidak meninggalkan sisa file konfigurasi di sistem host seperti yang sering terjadi saat uninstall paket dari apt. 

2. Jelaskan perbedaan document root Apache (/usr/local/apache2/htdocs/) vs Nginx (/usr/share/nginx/html/). Perbedaannya murni pada konvensi path yang ditetapkan masing-masing software. 

   - Apache menggunakan /usr/local/apache2/htdocs/ sebagai document root default karena image resminya di-build dari source menggunakan prefix /usr/local/apache2/, sehingga seluruh struktur direktori (config, logs, htdocs) berada di bawah path tersebut. 

   - Nginx menggunakan /usr/share/nginx/html/ karena mengikuti konvensi FHS (Filesystem Hierarchy Standard) Linux di mana konten web statis ditempatkan di bawah /usr/share/. 

Secara fungsional keduanya identik keduanya adalah direktori tempat web server mencari file yang akan dikirim ke browser saat ada request. Implikasi praktisnya adalah saat membuat bind mount atau COPY di Dockerfile, path tujuan harus disesuaikan dengan masing-masing software ini. 

3. Apa itu SSL Termination dan mengapa dilakukan di reverse proxy? SSL Termination adalah proses mendekripsi traffic HTTPS yang masuk di satu titik, lalu meneruskan request tersebut ke backend sebagai HTTP biasa (tidak terenkripsi) di dalam network internal. Reverse proxy seperti Nginx yang melakukan SSL Termination berarti ia yang memegang certificate dan private key, menangani proses TLS handshake dengan client, lalu berkomunikasi dengan backend (Apache, Flask) menggunakan HTTP plaintext di dalam Docker network yang sudah terisolasi. 

Alasan dilakukan di reverse proxy dan bukan di masing-masing backend: pertama, sentralisasi certificate hanya perlu satu certificate untuk semua backend, tidak perlu mendistribusikan certificate ke setiap service; kedua, 

performa proses kriptografi TLS dibebankan ke satu titik yang bisa dioptimasi, backend tidak perlu mengalokasikan resource untuk enkripsi; ketiga, simplifikasi backend Flask atau Apache tidak perlu dikonfigurasi untuk SSL sama sekali; keempat, network internal aman traffic antar container di Docker network internal sudah terisolasi, sehingga HTTP plaintext di sana tidak berisiko seperti di jaringan publik. 

4. Apa perbedaan name-based dan IP-based virtual hosting? IP-based virtual hosting menggunakan IP address yang berbeda untuk setiap website server harus memiliki beberapa IP address, dan request ke IP tertentu diarahkan ke virtual host yang sesuai. Pendekatan ini boros IP address dan tidak praktis di era IPv4 yang terbatas. 

Name-based virtual hosting menggunakan satu IP address untuk banyak website, dibedakan berdasarkan nilai header Host yang dikirim browser dalam setiap HTTP request. Ketika browser mengakses site1.lab, ia mengirim Host: site1.lab di header, dan web server menggunakan nilai ini untuk menentukan virtual host mana yang harus merespons. Inilah yang digunakan di praktikum ini satu container Apache dengan satu IP melayani site1.lab dan site2.lab secara bersamaan berdasarkan header ServerName. Name-based virtual hosting adalah standar yang hampir universal digunakan saat ini karena efisiensi penggunaan IP address. 

5. Mengapa self-signed certificate menghasilkan warning di browser? Browser mempercayai sebuah certificate SSL bukan karena isi certificate-nya, melainkan karena certificate tersebut ditandatangani oleh Certificate Authority (CA) yang sudah ada dalam trust store browser. Trust store adalah daftar CA terpercaya (seperti DigiCert, Let's Encrypt, Comodo) yang sudah diverifikasi secara independen dan dimasukkan ke dalam browser atau sistem operasi. 

Self-signed certificate ditandatangani oleh dirinya sendiri  tidak ada CA pihak ketiga yang memverifikasi bahwa pemilik certificate benar-benar pemilik domain tersebut. Browser tidak mengenal "otoritas" yang menandatangani certificate ini, sehingga tidak bisa memvalidasi keasliannya dan menampilkan warning "Your connection is not private". Warning ini bukan berarti enkripsinya lemah data tetap terenkripsi melainkan berarti identitas server tidak dapat diverifikasi oleh pihak ketiga yang terpercaya. Untuk production, solusinya menggunakan certificate dari CA publik seperti Let's Encrypt yang gratis dan diakui semua browser. 

## **Post-lab** 

1. Bandingkan response header dari Apache vs Nginx. Header apa yang menunjukkan software web server? 

   - Header yang paling jelas menunjukkan software web server adalah Server. Caranya dengan membandingkan header response menggunakan curl -I: 

Pada response dari Apache, header Server akan menampilkan sesuatu seperti Server: Apache/2.4.62 (Unix). Pada response dari Nginx (baik sebagai server maupun proxy), header Server akan menampilkan Server: nginx/1.27.x. Ketika mengakses via Nginx reverse proxy ke Apache, yang terlihat di response adalah header Nginx karena Nginx yang merespons langsung ke client. Apache bisa menyembunyikan versinya dengan direktif ServerTokens Prod, dan Nginx dengan server_tokens off, yang merupakan praktik keamanan standar agar versi software tidak terekspos ke publik 

2. Jika Nginx proxy down, apakah Apache masih bisa diakses langsung? Bagaimana cara testnya? 

Ya, Apache masih bisa diakses langsung selama container apache-web masih berjalan, karena Apache berjalan sebagai service independen. Nginx hanyalah reverse proxy di depannya ia tidak mempengaruhi apakah Apache bisa menerima koneksi atau tidak. 

Cara testnya: pertama, stop container Nginx dengan docker stop nginx-proxy. Kedua, coba akses via Nginx hasilnya akan gagal karena proxy tidak ada. Ketiga, akses Apache langsung dengan cara menambahkan port mapping sementara atau exec langsung dari dalam network: 

Hasilnya menunjukkan Apache tetap merespons secara normal, membuktikan kedua service benar-benar independent. 

3. Tunjukkan bahwa X-Real-IP header diteruskan dengan benar dari Nginx ke Flask. 

Header X-Real-IP diteruskan oleh Nginx melalui direktif proxy_set_header X-Real-IP $remote_addr di konfigurasi. Flask kemudian bisa membaca header ini dan menampilkannya di response. Cara verifikasinya: 

Pada response JSON dari Flask, akan ada field yang menampilkan IP pengirim yang diambil dari header X-Real-IP, bukan IP internal container Nginx. Nilai yang muncul seharusnya adalah IP host (127.0.0.1 atau IP lokal) bukan IP internal Docker container Nginx (misalnya 172.x.x.x). Di dalam kode Flask, header dibaca dengan request.headers.get('X-Real-IP') dan ini membuktikan Nginx telah meneruskan IP asli client. Jika mengakses tanpa Nginx (langsung ke Flask port 5000), header X-Real-IP tidak akan ada di request 

4. Jelaskan mengapa Flask app perlu terhubung ke dua network (web-net dan db-net). 

Flask perlu ada di web-net dan db-net sekaligus karena ia berperan sebagai jembatan antara dua lapisan aplikasi yang sengaja diisolasi. 

Flask harus berada di web-net agar bisa menerima request yang di-proxy oleh Nginx. Nginx hanya tahu cara menghubungi Flask melalui nama flask-app, dan komunikasi ini hanya mungkin jika keduanya berada di network yang sama. Tanpa web-net, Nginx tidak bisa menjangkau Flask sama sekali. 

Flask harus berada di db-net agar bisa terhubung ke PostgreSQL di db:5432. PostgreSQL sengaja tidak dimasukkan ke web-net sebagai langkah keamanan database tidak boleh bisa dijangkau langsung dari layer web. Hanya Flask yang berhak berkomunikasi dengan database. 

Desain dua network ini menerapkan prinsip least privilege Nginx hanya bisa bicara ke Flask, Flask bisa bicara ke Nginx dan PostgreSQL, tetapi Nginx tidak punya jalur langsung ke PostgreSQL. Jika ada celah keamanan di layer Nginx, attacker tidak bisa langsung menyerang database. 

5. Apa yang terjadi jika file server.key atau server.crt dihapus saat container running? 

   - Nginx membaca file certificate dan private key satu kali saat proses worker pertama kali distart dan memuatnya ke memory. Artinya, jika file server.crt atau server.key dihapus saat container sedang berjalan, koneksi HTTPS yang sudah aktif maupun yang baru masuk tetap bisa diproses karena Nginx menggunakan data yang sudah ada di memory, bukan membaca file setiap ada request. 

Namun dampaknya terasa saat Nginx perlu reload konfigurasi atau restart: jika dijalankan nginx -s reload atau container di-restart, Nginx akan mencoba membaca ulang file certificate dari disk. Karena file sudah tidak ada, proses reload atau start akan gagal dengan error seperti cannot load certificate "/etc/nginx/certs/server.crt": BIO_new_file() failed. Container akan berhenti atau masuk ke state error dan tidak bisa menerima koneksi HTTPS sama sekali. 

Solusinya: pastikan volume ./certs selalu tersedia dan tidak dihapus. Untuk production, simpan certificate di secret manager (Docker Secrets atau Vault) dan pastikan ada monitoring yang memperingatkan jika certificate mendekati expired atau hilang. 

## **DOCKER-INTRO Database Service di Docker — PostgreSQL WORKSHOP ADMIN JARINGAN** 

NAMA: AQILA WISAM MADANI MA’MURRIE NRP : 3124600041 KELAS : D4 IT B KELOMPOK : 2 TANGGAL PRAKTIKUM : 6 MEI 2026 DOSEN : Dr Ferry Astika Saputra ST, M.Sc 

## **POLITEKNIK ELEKTRONIKA NEGERI SURABAYA** 

**2025/2026** 

## **MODUL 4: Database Service di Docker — PostgreSQL LANGKAH PRAKTIKUM** 

## **Langkah 0: Persiapan Project** 

mkdir -p ~/docker-lab/postgresql/{init,config,backup} 

cd ~/docker-lab/postgresql 

## **Langkah 1: Deploy PostgreSQL dengan Docker Compose** 

1.1 Buat init script (dijalankan saat pertama kali) 

cat > init/01-create-schema.sql << 'EOF' 

- -- ============================================== 

- -- Init Script: Database Schema untuk Lab PENS 

- -- Dijalankan otomatis saat container pertama kali start 

- -- ============================================== 

## -- Buat database tambahan 

CREATE DATABASE inventory_db; 

-- Gunakan database utama (labdb sudah dibuat via env) 

\c labdb 

- -- Buat schema 

CREATE SCHEMA IF NOT EXISTS app; 

-- Tabel: Mahasiswa 

CREATE TABLE app.mahasiswa ( id SERIAL PRIMARY KEY, 

nrp VARCHAR(15) UNIQUE NOT NULL, nama VARCHAR(100) NOT NULL, kelas CHAR(1) CHECK (kelas IN ('A', 'B', 'C', 'D')), kelompok INTEGER CHECK (kelompok BETWEEN 1 AND 10), email VARCHAR(100), 

created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ); 

-- Tabel: Mata Kuliah 

CREATE TABLE app.matakuliah ( id SERIAL PRIMARY KEY, kode VARCHAR(10) UNIQUE NOT NULL, nama VARCHAR(100) NOT NULL, sks INTEGER CHECK (sks BETWEEN 1 AND 6) 

); 

-- Tabel: Nilai (relasi many-to-many) CREATE TABLE app.nilai ( id SERIAL PRIMARY KEY, mahasiswa_id INTEGER REFERENCES app.mahasiswa(id) ON DELETE CASCADE, 

matakuliah_id INTEGER REFERENCES app.matakuliah(id) ON DELETE CASCADE, nilai_angka NUMERIC(5,2) CHECK (nilai_angka BETWEEN 0 AND 100), grade CHAR(2), 

semester VARCHAR(10), 

UNIQUE(mahasiswa_id, matakuliah_id, semester) 

## ); 

- -- Tabel: Log Aktivitas (untuk Modul 5 logging) 

CREATE TABLE app.activity_log ( 

id BIGSERIAL PRIMARY KEY, 

timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP, level VARCHAR(10) DEFAULT 'INFO', 

source VARCHAR(50), message TEXT, metadata JSONB 

## ); 

- -- Index untuk performa query 

CREATE INDEX idx_mahasiswa_kelas ON app.mahasiswa(kelas); CREATE INDEX idx_mahasiswa_nrp ON app.mahasiswa(nrp); CREATE INDEX idx_nilai_semester ON app.nilai(semester); CREATE INDEX idx_activity_log_timestamp ON app.activity_log(timestamp); CREATE INDEX idx_activity_log_level ON app.activity_log(level); CREATE INDEX idx_activity_log_metadata ON app.activity_log USING GIN(metadata); 

- -- Insert sample data 

INSERT INTO app.matakuliah (kode, nama, sks) VALUES 

('JAR01', 'Administrasi Jaringan', 3), 

('SBD01', 'Sistem Basis Data', 3), 

('SO01',  'Sistem Operasi', 2), 

('WEB01', 'Pemrograman Web', 3); 

INSERT INTO app.mahasiswa (nrp, nama, kelas, kelompok, email) VALUES 

('3122600001', 'Ahmad Fauzi', 'A', 1, 'ahmad@student.pens.ac.id'), 

('3122600002', 'Budi Santoso', 'A', 1, 'budi@student.pens.ac.id'), 

('3122600003', 'Citra Dewi', 'B', 2, 'citra@student.pens.ac.id'), 

('3122600004', 'Dian Pratama', 'B', 2, 'dian@student.pens.ac.id'), 

('3122600005', 'Eka Putra', 'C', 3, 'eka@student.pens.ac.id'); 

INSERT INTO app.nilai (mahasiswa_id, matakuliah_id, nilai_angka, grade, semester) VALUES 

(1, 1, 85.50, 'A', '2025-1'), 

(1, 2, 78.00, 'B+', '2025-1'), 

(2, 1, 92.00, 'A', '2025-1'), 

(3, 1, 70.25, 'B', '2025-1'), (4, 3, 88.75, 'A', '2025-1'); 

-- Buat read-only user untuk aplikasi CREATE USER app_reader WITH PASSWORD 'reader123'; GRANT USAGE ON SCHEMA app TO app_reader; 

GRANT SELECT ON ALL TABLES IN SCHEMA app TO app_reader; 

ALTER DEFAULT PRIVILEGES IN SCHEMA app GRANT SELECT ON TABLES TO app_reader; 

RAISE NOTICE 'Database initialization completed successfully!'; EOF 

1.2 Buat custom PostgreSQL config 

cat > config/custom-postgresql.conf << 'EOF' 

# ============================================== 

# Custom PostgreSQL Configuration untuk Lab 

# ============================================== 

# Connection listen_addresses = '*' max_connections = 50 

# Memory (sesuaikan untuk container dengan RAM terbatas) shared_buffers = 128MB work_mem = 4MB maintenance_work_mem = 64MB effective_cache_size = 256MB 

# WAL & Checkpoint wal_level = replica max_wal_size = 256MB min_wal_size = 64MB 

# Logging logging_collector = on log_directory = '/var/log/postgresql' log_filename = 'postgresql-%Y-%m-%d.log' log_statement = 'mod' log_min_duration_statement = 1000 log_connections = on log_disconnections = on log_line_prefix = '%t [%p] %u@%d ' 

# Locale & Timezone timezone = 'Asia/Jakarta' log_timezone = 'Asia/Jakarta' 

## EOF 

1.3 Buat Docker Compose cat > docker-compose.yml << 'EOF' services: # --- PostgreSQL 16 --db: image: postgres:16-alpine container_name: postgres-db environment: POSTGRES_DB: labdb POSTGRES_USER: labuser POSTGRES_PASSWORD: labpass123 TZ: Asia/Jakarta ports: - "5432:5432" volumes: - pg-data:/var/lib/postgresql/data - ./init:/docker-entrypoint-initdb.d:ro - ./config/custom-postgresql.conf:/etc/postgresql/custom.conf:ro - ./backup:/backup - pg-logs:/var/log/postgresql command: > postgres -c config_file=/etc/postgresql/custom.conf -c hba_file=/var/lib/postgresql/data/pg_hba.conf networks: - db-net healthcheck: test: ["CMD-SHELL", "pg_isready -U labuser -d labdb"] interval: 10s timeout: 5s retries: 5 restart: unless-stopped # --- pgAdmin 4 (GUI) --pgadmin: image: dpage/pgadmin4:latest container_name: pgadmin4 

environment: PGADMIN_DEFAULT_EMAIL: admin@pens.ac.id PGADMIN_DEFAULT_PASSWORD: admin123 PGADMIN_LISTEN_PORT: 5050 ports: - "5050:5050" volumes: - pgadmin-data:/var/lib/pgadmin networks: - db-net depends_on: db: condition: service_healthy restart: unless-stopped 

volumes: pg-data: pg-logs: pgadmin-data: 

networks: db-net: EOF 

1.4 Deploy docker compose up -d docker compose ps 

# Tunggu hingga healthcheck pass 

docker compose logs db | tail -20 

## **Langkah 2: Koneksi dan Verifikasi Database** 

2.1 Koneksi via psql dari host 

# Install psql client (jika belum) sudo apt install -y postgresql-client 

# Koneksi ke database psql -h localhost -U labuser -d labdb 

# Di dalam psql: 

- \l                          -- list databases \dn                         -- list schemas \dt app.*                   -- list tabel di schema app \d+ app.mahasiswa           -- describe tabel mahasiswa SELECT * FROM app.mahasiswa; SELECT * FROM app.matakuliah; \q                          -- keluar 

## 2.2 Koneksi via docker exec 

# Masuk ke psql di dalam container 

docker exec -it postgres-db psql -U labuser -d labdb 

# Query join: Nilai mahasiswa SELECT m.nrp, m.nama, mk.nama AS matakuliah, n.nilai_angka, n.grade FROM app.nilai n 

JOIN app.mahasiswa m ON n.mahasiswa_id = m.id 

JOIN app.matakuliah mk ON n.matakuliah_id = mk.id ORDER BY m.nrp, mk.nama; 

\q 

## 2.3 Koneksi via pgAdmin4 

Buka browser: http://localhost:5050 Login: admin@pens.ac.id / admin123 Add New Server: 

Name: Lab PostgreSQL Host: db (nama service di Docker Compose) Port: 5432 

Database: labdb 

Username: labuser Password: labpass123 

Navigate: Servers → Lab PostgreSQL → Databases → labdb → Schemas → app → Tables 

Klik kanan tabel mahasiswa → View/Edit Data → All Rows 

## **Langkah 3: Operasi CRUD SQL** 

docker exec -it postgres-db psql -U labuser -d labdb << 'SQLEOF' 

## -- === CREATE === 

INSERT INTO app.mahasiswa (nrp, nama, kelas, kelompok, email) VALUES ('3122600010', 'Fajar Rizki', 'D', 5, 'fajar@student.pens.ac.id'); 

## -- === READ === 

-- Semua mahasiswa kelas A 

SELECT * FROM app.mahasiswa WHERE kelas = 'A'; 

-- Rata-rata nilai per matakuliah SELECT mk.nama, AVG(n.nilai_angka)::NUMERIC(5,2) AS rata_rata, COUNT(*) AS jumlah FROM app.nilai n JOIN app.matakuliah mk ON n.matakuliah_id = mk.id GROUP BY mk.nama ORDER BY rata_rata DESC; 

## -- === UPDATE === 

UPDATE app.mahasiswa SET email = 'fajar.rizki@student.pens.ac.id' WHERE nrp = '3122600010'; 

## -- === DELETE === 

DELETE FROM app.mahasiswa WHERE nrp = '3122600010'; 

-- === JSONB query (untuk tabel activity_log) === INSERT INTO app.activity_log (level, source, message, metadata) VALUES ('INFO', 'web-app', 'User login', '{"user": "admin", "ip": "192.168.1.10"}'); 

SELECT * FROM app.activity_log WHERE metadata->>'user' = 'admin'; 

## SQLEOF 

## **Langkah 4: Backup dan Restore** 

4.1 Backup database (pg_dump) 

# Backup dalam format custom (compressed, restorable) 

docker exec postgres-db pg_dump -U labuser -d labdb -Fc \ 

- -f /backup/labdb_backup.dump 

## # Backup dalam format SQL plain text 

docker exec postgres-db pg_dump -U labuser -d labdb \ 

- -f /backup/labdb_backup.sql 

## # Backup hanya schema app 

docker exec postgres-db pg_dump -U labuser -d labdb -n app -Fc \ 

- -f /backup/labdb_schema_app.dump 

## # Verifikasi file backup di host 

ls -la backup/ 

## 4.2 Restore database 

# Buat database baru untuk restore test 

docker exec postgres-db psql -U labuser -d postgres -c "CREATE DATABASE labdb_restore;" 

## # Restore dari custom format 

docker exec postgres-db pg_restore -U labuser -d labdb_restore \ /backup/labdb_backup.dump 

## # Verifikasi restore 

docker exec postgres-db psql -U labuser -d labdb_restore -c "SELECT * FROM app.mahasiswa;" 

4.3 Backup otomatis dengan cron di container # Buat script backup cat > backup/auto-backup.sh << 'BASH' 

## #!/bin/sh 

TIMESTAMP=$(date +%Y%m%d_%H%M%S) BACKUP_FILE="/backup/labdb_${TIMESTAMP}.dump" pg_dump -U labuser -d labdb -Fc -f "$BACKUP_FILE" echo "[$(date)] Backup created: $BACKUP_FILE" 

## # Hapus backup lebih dari 7 hari 

find /backup -name "labdb_*.dump" -mtime +7 -delete BASH 

chmod +x backup/auto-backup.sh 

## # Test jalankan manual 

docker exec postgres-db /backup/auto-backup.sh ls -la backup/ 

## **Langkah 5: Monitoring PostgreSQL** 

## 5.1 Statistik database 

docker exec -it postgres-db psql -U labuser -d labdb << 'SQLEOF' 

## -- Ukuran database 

SELECT pg_database.datname, pg_size_pretty(pg_database_size(pg_database.datname)) AS size FROM pg_database ORDER BY pg_database_size(pg_database.datname) DESC; 

-- Ukuran per tabel SELECT schemaname || '.' || tablename AS table_full, pg_size_pretty(pg_total_relation_size(schemaname || '.' || tablename)) AS total_size 

FROM pg_tables WHERE schemaname = 'app' ORDER BY pg_total_relation_size(schemaname || '.' || tablename) DESC; 

## -- Koneksi aktif 

SELECT pid, usename, datname, client_addr, state, query_start, query 

FROM pg_stat_activity WHERE datname = 'labdb'; 

- -- Statistik tabel (hits, reads, cache ratio) 

SELECT relname, 

seq_scan, seq_tup_read, 

idx_scan, idx_tup_fetch, 

n_tup_ins, n_tup_upd, n_tup_del 

FROM pg_stat_user_tables WHERE schemaname = 'app'; 

## SQLEOF 

## 5.2 Cek PostgreSQL log 

# Lihat log PostgreSQL 

docker exec postgres-db ls /var/log/postgresql/ 

docker exec postgres-db cat /var/log/postgresql/postgresql-$(date +%Y-%m-%d).log | tail -30 

## **PERTANYAAN** 

## **Pre-lab** 

1. Apa fungsi file/folder /docker-entrypoint-initdb.d/ di image PostgreSQL? Folder /docker-entrypoint-initdb.d/ adalah mekanisme inisialisasi otomatis yang disediakan image resmi PostgreSQL. Saat container PostgreSQL pertama kali dijalankan dan direktori data (PGDATA) masih kosong, entrypoint script akan 

memindai folder ini dan mengeksekusi semua file .sql dan .sh yang ditemukan secara berurutan sesuai urutan alfanumerik nama file. Itulah mengapa penamaan file menggunakan prefix angka seperti 01-create-schema.sql, 02-seed-data.sql — untuk memastikan urutan eksekusi yang benar. 

Mekanisme ini hanya berjalan sekali saja — pada saat volume masih kosong dan PostgreSQL melakukan initdb untuk pertama kali. Jika volume sudah berisi data (container pernah dijalankan sebelumnya), folder ini diabaikan sepenuhnya meski isinya berubah. Ini adalah fitur yang sangat berguna untuk otomatisasi pembuatan schema, user, dan data awal tanpa perlu menjalankan script secara manual setelah container berjalan. 

2. Mengapa POSTGRES_PASSWORD wajib diset? Apa risikonya jika tidak ada password? 

   - Image resmi PostgreSQL menolak untuk start jika POSTGRES_PASSWORD tidak diset dan tidak ada konfigurasi alternatif yang diberikan ini adalah keputusan desain yang disengaja oleh maintainer image untuk mencegah deployment database tanpa password secara tidak sengaja 

Risikonya sangat serius jika dibiarkan tanpa password: siapapun yang bisa menjangkau port PostgreSQL (5432) dapat langsung terhubung sebagai superuser tanpa autentikasi apapun dan memiliki akses penuh ke seluruh database termasuk membaca, mengubah, menghapus semua data, bahkan menghapus seluruh database cluster. Di lingkungan cloud atau server yang port-nya terbuka ke internet, ini berarti database bisa dieksploitasi dalam hitungan menit oleh automated scanner. Bahkan di lingkungan development lokal, kebiasaan tidak memakai password menormalisasi praktik buruk yang berbahaya jika terbawa ke production. 

3. Jelaskan perbedaan antara pg_dump format custom (-Fc) dan format SQL plain text. 

   - Format SQL plain text (default tanpa flag format) menghasilkan file berisi perintah SQL murni yang bisa dibaca manusia dan dieksekusi dengan psql. Kelebihannya sangat portabel bisa dibuka di text editor, bisa diedit secara manual, dan bisa di-restore ke PostgreSQL versi berbeda atau bahkan database lain yang kompatibel. Kelemahannya adalah ukuran file besar karena tidak ada kompresi, dan proses restore harus linear dari awal sampai akhir. 

   - Format custom (-Fc) adalah format biner terkompresi yang eksklusif milik PostgreSQL. Kelebihannya: ukuran file jauh lebih kecil karena menggunakan kompresi zlib, proses restore lebih cepat, dan yang terpenting mendukung restore selektif dengan pg_restore bisa memilih hanya tabel atau schema tertentu yang ingin di-restore tanpa harus memproses seluruh file. Format ini juga mendukung restore paralel dengan flag -j untuk mempercepat proses pada database besar. Kelemahannya tidak bisa dibaca manusia dan hanya bisa di-restore menggunakan pg_restore, tidak bisa di-pipe langsung ke psql. 

Untuk production, format custom selalu lebih disarankan karena efisiensi ruang dan fleksibilitas restore-nya. 

4. Apa itu shared_buffers dan mengapa perlu disesuaikan untuk container? shared_buffers adalah parameter PostgreSQL yang menentukan berapa banyak memory yang dialokasikan sebagai cache bersama untuk menyimpan halaman data (data pages) yang sering diakses. Ketika query membutuhkan data, PostgreSQL pertama kali mencari di shared_buffers jika ada (cache hit) langsung dikembalikan tanpa membaca disk, jika tidak ada (cache miss) baru membaca dari disk dan menyimpan salinannya di shared_buffers untuk akses berikutnya. 

Rekomendasi umum untuk server fisik adalah mengatur shared_buffers sebesar 25% dari total RAM. Namun di lingkungan container, situasinya berbeda: container biasanya diberi memory limit yang jauh lebih kecil dari total RAM host, dan banyak container bisa berjalan bersamaan berbagi RAM yang sama. Jika shared_buffers mengikuti default PostgreSQL (128MB) atau diset terlalu besar tanpa mempertimbangkan memory limit container, PostgreSQL bisa melebihi batas memory container dan di-kill oleh kernel (OOM Killer). Sebaliknya jika terlalu kecil, performa query buruk karena sering terjadi cache miss. Nilai yang wajar untuk container lab dengan RAM terbatas adalah 128MB dengan effective_cache_size disesuaikan proporsional. 

5. Mengapa data PostgreSQL harus disimpan di Docker Volume, bukan di container layer? 

Container layer (writable layer) menggunakan copy-on-write filesystem yang dirancang untuk perubahan sementara selama container hidup bukan untuk penyimpanan data jangka panjang. Ada beberapa alasan kritis mengapa PostgreSQL tidak boleh menyimpan data di container layer: 

Pertama, data hilang permanen saat container dihapus (docker rm) ini skenario yang sangat mudah terjadi secara tidak sengaja. Kedua, performa buruk operasi I/O melalui copy-on-write filesystem (seperti overlay2) secara signifikan lebih lambat dibanding akses langsung ke volume, dan PostgreSQL sangat sensitif terhadap performa I/O terutama untuk operasi WAL (Write-Ahead Log). Ketiga, tidak bisa di-share volume bisa di-mount ke container lain untuk backup atau replikasi, sedangkan container layer tidak. Keempat, tidak bisa di-backup dengan mudah volume bisa di-backup dengan one-liner docker run --volumes-from, sedangkan data di container layer memerlukan cara yang lebih rumit. 

## **Post-lab** 

1. Jalankan docker compose down lalu docker compose up -d. Apakah data mahasiswa masih ada? Buktikan. 

Data mahasiswa tetap ada setelah siklus down-up tersebut. Pembuktiannya dengan menjalankan query setelah container kembali running: 

Data tetap ada karena docker compose down tanpa flag -v hanya menghapus container dan network, sementara named volume pg-data tetap tersimpan di host di /var/lib/docker/volumes/. Saat container baru dibuat, ia me-mount volume yang sama dan PostgreSQL menemukan data directory yang sudah terisi sehingga langsung melanjutkan tanpa inisialisasi ulang. 

2. Jalankan docker compose down -v lalu docker compose up -d. Apa yang terjadi? Apakah init script dijalankan ulang? 

   - Setelah docker compose down -v, volume pg-data dihapus permanen. Saat docker compose up -d dijalankan kembali, PostgreSQL mendapati PGDATA kosong dan menjalankan proses initdb dari awal. Karena volume kosong, init script di /docker-entrypoint-initdb.d/ dijalankan ulang secara otomatis, sehingga schema app, semua tabel, index, dan data sample disisipkan kembali seperti pertama kali. 

3. Bandingkan ukuran file backup format custom vs SQL. Mana yang lebih kecil dan mengapa? 

File format custom (.dump) jauh lebih kecil bisa 3–5 kali lebih kecil dari format SQL plain text untuk database yang sama. Alasannya adalah format custom menggunakan kompresi zlib secara internal terhadap data sebelum ditulis ke file. Format SQL plain text menyimpan setiap perintah INSERT, CREATE TABLE, ALTER TABLE, dan komentar sebagai teks biasa tanpa kompresi apapun semakin banyak data, semakin besar perbedaan ukurannya. Untuk database besar di production yang berisi jutaan baris, perbedaan ukuran ini bisa mencapai puluhan GB dan sangat signifikan untuk storage dan transfer biaya. 

4. Buat query yang menampilkan mahasiswa yang belum memiliki nilai di semester apapun. 

   - Query menggunakan LEFT JOIN antara tabel mahasiswa dan nilai, lalu memfilter baris di mana tidak ada pasangan di tabel nilai (hasilnya NULL): 

Ketiga query menghasilkan output yang sama. Metode LEFT JOIN dan NOT EXISTS lebih direkomendasikan karena performanya lebih baik dan perilakunya lebih prediktif dibanding NOT IN saat ada nilai NULL. Dari data sample yang diinsert di init script, mahasiswa dengan id yang tidak memiliki entri apapun di tabel nilai akan muncul di hasil query ini. 

5. Jelaskan peran user app_reader yang dibuat di init script. Apa bedanya dengan labuser? 

labuser adalah superuser (atau minimal user dengan hak penuh) yang dibuat melalui environment variable POSTGRES_USER. Ia memiliki hak CREATE, INSERT, UPDATE, DELETE, DROP, ALTER, dan TRUNCATE pada seluruh database pada dasarnya bisa melakukan apapun termasuk menghapus tabel atau bahkan seluruh database. User ini digunakan oleh aplikasi backend (Flask) dan untuk administrasi database. 

app_reader adalah read-only user yang dibuat di init script dengan hak yang sangat terbatas secara eksplisit: 

app_reader hanya bisa menjalankan SELECT pada tabel-tabel di schema app tidak bisa INSERT, UPDATE, DELETE, tidak bisa membuat tabel baru, tidak bisa mengakses schema lain. Jika credential app_reader bocor atau aplikasi yang menggunakannya dieksploitasi, attacker hanya bisa membaca data, tidak bisa memodifikasi atau menghapusnya. 

Ini menerapkan prinsip least privilege setiap komponen sistem hanya mendapat hak akses minimum yang diperlukan untuk fungsinya. Misalnya, service reporting atau dashboard yang hanya perlu membaca data menggunakan app_reader, sementara hanya service yang benar-benar perlu menulis data yang menggunakan labuser. Dengan cara ini, jika salah satu service dikompromikan, radius kerusakan yang bisa dilakukan attacker menjadi terbatas. 

## **DOCKER-INTRO Logging Service Docker dengan PostgreSQL WORKSHOP ADMIN JARINGAN** 

NAMA: AQILA WISAM MADANI MA’MURRIE NRP : 3124600041 KELAS : D4 IT B KELOMPOK : 2 TANGGAL PRAKTIKUM : 6 MEI 2026 DOSEN : Dr Ferry Astika Saputra ST, M.Sc 

## **POLITEKNIK ELEKTRONIKA NEGERI SURABAYA** 

## **2025/2026** 

## **Pre-Lab** 

1. Mengapa centralized logging penting di lingkungan container? 

2. Apa perbedaan antara Docker logging driver json-file dan fluentd? 

3. Jelaskan keuntungan menyimpan log di database (PostgreSQL) vs file text. 

4. Apa itu structured logging dan mengapa lebih baik daripada plain text log? 

5. Mengapa Fluent Bit lebih cocok untuk sidecar/edge collection dibanding Fluentd? 

## **Jawaban** 

1. Centralized logging penting karena container bersifat: 

   - ephemeral 

   - dinamis 

   - mudah dibuat dan dihapus 

   - tersebar di banyak service 

Tanpa centralized logging, log hanya berada di dalam masing-masing container dan bisa hilang saat container restart atau dihapus. 

## 2. 

- a. Json-file 

   - default logging driver Docker 

   - Log disimpan sebagai file JSON lokal di host 

   - Sederhana 

   - Tidak butuh service tambahan 

   - Cocok untuk development kecil 

   - Sulit untuk central aggregation 

## b. fluentd 

   - Docker langsung mengirim log ke Fluentd/Fluent Bit 

   - Mendukung centralized logging 

   - Scalable 

   - Real-time forwarding 

   - Mendukung parsing/filtering 

   - Cocok production dan distributed system 

3. Menyimpan log di database seperti PostgreSQL memiliki keuntungan dalam hal query, filtering, agregasi, pencarian, dan analisis data. Log dapat dicari berdasarkan level, waktu, service, atau field tertentu dengan cepat menggunakan SQL. Database juga mendukung indexing, backup, retention policy, dan integrasi dengan dashboard monitoring. Sebaliknya, file text lebih sederhana tetapi sulit dianalisis dalam skala besar karena pencarian dan pengolahan data harus dilakukan secara manual atau menggunakan tools tambahan. 

4. Structured logging adalah metode pencatatan log dalam format terstruktur sehingga setiap informasi log memiliki field yang jelas dan konsisten. Structured logging lebih baik daripada plain text log karena lebih mudah diproses oleh mesin, lebih mudah dicari, lebih konsisten, dan lebih cocok untuk sistem monitoring modern. Structured logging juga mempermudah filtering, agregasi, observability, dan integrasi dengan sistem analitik maupun distributed tracing. 

5. Fluent Bit lebih cocok untuk sidecar atau edge collection karena memiliki konsumsi resource yang rendah, ukuran kecil, startup cepat, dan throughput tinggi. Fluent Bit dirancang khusus untuk pengumpulan dan forwarding log dengan overhead minimal sehingga sangat efisien digunakan di container, Kubernetes, edge computing, maupun environment dengan resource terbatas. Sementara itu, Fluentd lebih berat karena menyediakan fitur pemrosesan data dan plugin yang lebih kompleks sehingga lebih cocok digunakan sebagai aggregator pusat dibanding collector ringan di edge. 

## **- Langkah langkah Praktikum** 

## 1. docker compose ps — 5 service running 

2. docker compose logs fluent-bit — Fluent Bit menerima log (JSON lines di stdout) 

## 3. SELECT COUNT(*) FROM logs.fluentbit — jumlah total log > 0 

## 4. SELECT tag, time, data FROM logs.fluentbit LIMIT 3 — raw 3-kolom data 

## 5. SELECT * FROM logs.recent_logs LIMIT 10 — log terbaru via view 

## 6. SELECT * FROM logs.structured_logs LIMIT 10 — parsed JSON log 

## 7. Query distribusi per tag — output tabe 

## 8. Query distribusi per level — output tabel 

## 9. SELECT * FROM logs.error_summary — summary error 

## 10. Query log rate per menit — output tabel 

11. curl /api/logs/stats — response JSON 

## 12. curl /api/logs/stats — response JSON 

## **Post-Lab** 

1. Berapa total log yang masuk ke PostgreSQL setelah 5 menit? Tunjukkan distribusi per container dan per level. 

2. Tulis query SQL yang menampilkan log rate per menit selama 10 menit terakhir. 

3. Apa yang terjadi jika container fluent-bit di-stop? Apakah container lain juga stop? Apakah log hilang? 

4. Jelaskan alur sebuah log entry dari log-generator stdout sampai masuk ke tabel container_logs. 

5. Modifikasi LOG_INTERVAL menjadi 0.5 detik. Berapa log rate per menit yang dihasilkan? 

## **Jawaban** 

## 1. Total log setelah 5 menit: 

Distribusi log per tag/container: 

Distribusi log per level: 

2.  Query SQL @' SELECT date_trunc('minute', time) AS minute, COUNT(*) AS logs_per_minute FROM logs.fluentbit WHERE time > NOW() - INTERVAL '10 minutes' GROUP BY minute ORDER BY minute; '@ | docker exec -i postgres-db psql -U labuser -d labdb 

3. Ketika container fluent-bit distop, container lain tidak akan hilang 

Lalu untuk log tidak menghilang dan bertambah ketika fluent-bit kembali hidup 

4. Alur sebuah log entry dari log-generator stdout sampai masuk ke 

   - container_logs 

      - Docker logging driver menangkap output container 

      - Docker mengirim log ke endpoint Fluent Bit pada 24224 

      - Fluent Bit menerima log lewat input forward 

      - parser membaca field JSON seperti timestamp, level, message 

      - filter modify atau parser menyesuaikan field 

      - output pgsql mengirim data ke PostgreSQL 

      - PostgreSQL menyimpan ke tabel logs.container_logs 

## 5. Produksi log akan lebih cepat dan menghasilkan log yang lebih banyak 3 detik 

## 0.5 detik 

## **DOCKER-INTRO Grafana Service Docker untuk Monitoring Resource WORKSHOP ADMIN JARINGAN** 

NAMA: AQILA WISAM MADANI MA’MURRIE NRP : 3124600041 KELAS : D4 IT B KELOMPOK : 2 TANGGAL PRAKTIKUM : 25 MEI 2026 DOSEN : Dr Ferry Astika Saputra ST, M.Sc 

## **POLITEKNIK ELEKTRONIKA NEGERI SURABAYA** 

**2025/2026** 

## **Pre-Lab** 

1. Jelaskan perbedaan model pull-based (Prometheus) dan push-based (Fluent Bit) dalam pengumpulan data. 

2. Apa itu PromQL? Berikan contoh query untuk menghitung rata-rata CPU usage dalam 5 menit terakhir. 

3. Mengapa cAdvisor membutuhkan akses ke /var/run/docker.sock dan /sys? 

4. Apa keuntungan Grafana provisioning (file YAML) dibanding konfigurasi manual via UI? 

5. Jelaskan perbedaan antara Gauge, Counter, dan Histogram dalam Prometheus metrics. 

## **Jawaban** 

1. Pada model _**pull-based**_ , server pemantau (Prometheus) bertindak aktif untuk menarik atau mengambil ( _scrape_ ) metrik secara berkala dari setiap target melalui _endpoint_ tertentu, seperti /metrics. Sebaliknya, pada model _**push-based**_ , agen yang berada di titik target (seperti Fluent Bit) yang bertindak aktif untuk mengirimkan atau mendorong data log/metrik ke tujuan atau server pusat. 

2. **PromQL (Prometheus Query Language)** adalah bahasa kueri bawaan Prometheus yang digunakan untuk mengekstrak, memanipulasi, dan memvisualisasikan data _time-series_ dari Prometheus atau di dalam Grafana. Contoh _query_ untuk rata-rata _CPU usage_ dalam 5 menit terakhir adalah: 100 - 

   - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100). 

3. cAdvisor bertugas mengekspos metrik secara spesifik per- _container_ Docker. Akses ke /var/run (termasuk _socket_ Docker) diperlukan agar cAdvisor bisa berkomunikasi dengan _daemon_ Docker untuk melacak _container_ apa saja yang sedang berjalan di _host_ . Sementara itu, akses ke direktori /sys diperlukan untuk membaca data statistik fundamental sistem dari dalam _cgroups_ (Control Groups) kernel Linux yang mencatat konsumsi _resource_ aktual (seperti CPU dan memori) dari masing-masing _container_ . 

4. Keuntungan utamanya adalah otomasi; konfigurasi _data source_ maupun _dashboard_ dapat langsung terpasang dan siap digunakan saat Grafana pertama kali dijalankan ( _start_ ) tanpa perlu campur tangan manual via _User Interface_ (UI). Hal ini memastikan konfigurasi yang konsisten, mudah direplikasi, serta meminimalkan risiko kesalahan manusia (sejalan dengan konsep _Infrastructure as Code_ ). 

5. Berdasarkan implementasi metrik pada modul: 

      - **Counter** : Digunakan untuk metrik nilai kumulatif yang ukurannya hanya bisa bertambah naik atau di-reset ke nol (contoh: akumulasi total HTTP _requests_ yang masuk). 

      - **Gauge** : Digunakan untuk metrik nilai yang secara dinamis bisa naik ataupun turun seiring berjalannya waktu (contoh: jumlah sisa memori, total koneksi _database_ aktif saat ini). 

      - **Histogram** : Digunakan untuk mengumpulkan sampel data dari suatu kejadian lalu mengelompokkannya ke dalam _buckets_ atau keranjang-keranjang rentang nilai (contoh: observasi latensi durasi sebuah _request_ ke dalam keranjang 0.01 detik, 0.5 detik, 5.0 detik, dst). 

## **- Langkah langkah Praktikum** 

1. docker compose ps — 9 service running 

Screenshot ini membuktikan bahwa seluruh orkestrasi berhasil dan kesembilan _service_ berjalan tanpa _error_ . 

2. Prometheus Targets — semua status UP 

Menunjukkan bahwa Prometheus berhasil melakukan _scrape_ atau menarik data dari semua target metrik yang dikonfigurasi tanpa masalah jaringan. 

3. Prometheus query browser — PromQL CPU usage 

## Memastikan bahwa bisa dilakukan _query_ data mentah secara langsung di antarmuka Prometheus menggunakan sintaks PromQL. 4. curl localhost:5000/metrics — Flask Prometheus metrics 

Memvalidasi bahwa aplikasi _backend_ Flask yang dibuat sukses mengekspos metrik kustomnya agar bisa dibaca oleh Prometheus. 

## 5. Grafana login — halaman utama setelah login 

Membuktikan bahwa _container_ Grafana sudah terekspos ke _host_ dan UI-nya dapat diakses serta digunakan untuk _login_ . 

6. Data sources — Prometheus dan PostgreSQL keduanya OK 

Menandakan integrasi yang sukses antara Grafana dengan dua sumber data utamanya, yaitu Prometheus (untuk metrik) dan PostgreSQL (untuk log). 

7. Dashboard Docker Host Overview — keseluruhan 

Memperlihatkan bahwa metrik tingkat _host_ (CPU, memori, disk) berhasil dikumpulkan oleh Node Exporter dan divisualisasikan 

8. Dashboard Docker Host Overview — gauge CPU/Memory saat stress test (lonjakan terlihat) 

Menunjukkan bahwa sistem _monitoring_ merespons secara _real-time_ dengan mendeteksi dan menampilkan grafik lonjakan beban secara langsung. 

9. Dashboard Container Metrics — CPU per container 

Membuktikan cAdvisor berhasil melacak dan membedakan beban penggunaan CPU untuk masing-masing _container_ Docker secara spesifik. 

10. Dashboard Container Metrics — Memory per container 

Sama seperti poin sebelumnya, ini membuktikan cAdvisor sukses memantau alokasi konsumsi memori per _container_ . 

11. Dashboard Log Analytics — log volume time-series 

Memvalidasi pembacaan data dari tabel PostgreSQL untuk melihat pergerakan volume log aplikasi dari waktu ke waktu. 

12. Dashboard Log Analytics — pie chart level distribution 

Menunjukkan bahwa log tidak hanya disimpan, tapi bisa dikelompokkan dan dianalisis berdasarkan tingkat keparahannya (seperti ERROR, INFO, dsb). 

13. Custom panel yang dibuat — Flask HTTP Requests 

Membuktikan bahwa bisa dibangun visualisasi panel Grafana secara spesifik dari nol untuk memantau metrik khusus, bukan sekadar memakai _template_ bawaan. Ini menunjukkan bahwa kita bisa melihat grafik dari HTTP request di endpointnya 

## 14. Alerting rules — daftar alert yang dikonfigurasi 

Memastikan sistem _monitoring_ disetup secara proaktif untuk mengirim peringatan otomatis jika ada anomali atau metrik yang melampaui batas wajar. 

## **Post-Lab** 

1. Dari dashboard Container Metrics, container mana yang paling banyak menggunakan CPU dan memory? Mengapa? 

2. Saat stress test berjalan, berapa persen CPU usage yang terukur di Grafana? Bandingkan dengan output top atau htop di host. 

   - Ini membuktikan bahwa Node Exporter berhasil membaca metrik _host_ secara akurat. 

3. Buat query PromQL yang menampilkan 3 container dengan memory usage tertinggi. Tunjukkan query dan hasilnya. 

4. Dari dashboard Log Analytics, berapa rasio ERROR vs INFO log dalam 1 jam terakhir? Apakah ini normal untuk aplikasi production? 

5. Jika Prometheus container dihapus dan dibuat ulang (tanpa menghapus volume prom-data), apakah data historis metrik masih ada? Buktikan. 

Ya, data metrik historis masih ada dan utuh. Alasannya adalah mekanisme penyimpanan pada Docker. Pada file docker-compose.yml, direktori data Prometheus 

(/prometheus) di- _mount_ ke dalam _named volume_ Docker bernama prom-data. 

Menghapus _container_ (docker rm) hanya menghapus lapisan aplikasi sementara, tidak menghapus persisten _volume_ -nya. 

## **Jawaban** 

1. Grafik Container: 

grafana memakan memori cukup tinggi karena bertugas menyimpan data _time-series_ ke _memory_ sebelum di- _flush_ ke _disk_ , Dengan data yang lumayan fluktuatif. sementara cadvisor memakan CPU tinggi saat _stress test_ berlangsung dengan rata-rata sekitar 3.5%. 

2. Outpot top dan htop dibanding curl Hasil screenshot htop: 

Hasil CPU Usage dari Grafana 

3. Rasio PromQL 

topk(3, container_memory_usage_bytes{name!=""}) Kueri ini akan mengambil 3 nilai tertinggi dari metrik memori _container_ , dengan mengabaikan _container_ yang tidak bernama (biasanya _pause container_ atau _cgroup_ dasar). Hasilnya terlihat ada 3 container docker compose dengan confignya 4. Rasio Error dan info: 

Tidak, rasio ini tidak normal untuk skenario production yang sehat. Normalnya, log ERROR berada di bawah 1-5%. Alasan mengapa ERROR terlihat tinggi di lab ini adalah karena _script_ generator.py memang sudah dikonfigurasi ( _hardcoded_ ) untuk membuang beban ( _weight_ ) log secara spesifik, yakni INFO sebesar 50% dan ERROR sebesar 10%. 

5. Produksi log akan lebih cepat dan menghasilkan log yang lebih banyak 

Terminal menghapus docker 

Hasil saat di grafana: 

Ya, data metrik historis masih ada dan utuh. Alasannya adalah mekanisme penyimpanan pada Docker. Pada file docker-compose.yml, direktori data Prometheus 

(/prometheus) di- _mount_ ke dalam _named volume_ Docker bernama prom-data. Menghapus _container_ (docker rm) hanya menghapus lapisan aplikasi sementara, tidak menghapus persisten _volume_ -nya. 

