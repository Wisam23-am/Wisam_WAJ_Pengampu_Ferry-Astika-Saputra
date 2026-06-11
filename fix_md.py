import os, re

src_dir = r"c:\Kuliah\smt4\jaringan\WAJ"
dst_dir = r"c:\Kuliah\smt4\jaringan\modul-admin-jaringan"

for i in range(1, 7):
    fname = f"Modul_{i}.md"
    src_file = os.path.join(src_dir, fname)
    dst_file = os.path.join(dst_dir, fname)
    
    with open(src_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Memperbaiki link gambar agar langsung mengarah ke "gambar/"
    content = re.sub(r'!\[\]\([^)]*?gambar/', '![](gambar/', content)
    
    with open(dst_file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Semua file berhasil dipulihkan dan rute gambar telah diperbaiki.")
