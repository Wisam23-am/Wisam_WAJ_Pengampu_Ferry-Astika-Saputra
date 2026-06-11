import os
import sys

try:
    import pymupdf4llm
except ImportError:
    print("Library 'pymupdf4llm' belum terinstall. Silakan install dengan:")
    print("pip install pymupdf4llm")
    sys.exit(1)

def convert_pdf_to_md(pdf_path, md_path, img_dir):
    # Buat folder untuk gambar jika belum ada
    if not os.path.exists(img_dir):
        os.makedirs(img_dir)
        print(f"Folder gambar dibuat: {img_dir}")

    print(f"Memproses file PDF: {pdf_path}")
    print("Mengekstrak teks dan gambar... (Proses ini mungkin memakan waktu bergantung ukuran PDF)")
    
    # Menggunakan pymupdf4llm untuk convert PDF ke Markdown sekaligus mengekstrak gambar
    # write_images=True akan menyimpan gambar, image_path menentukan lokasi penyimpanannya
    try:
        md_text = pymupdf4llm.to_markdown(
            doc=pdf_path,
            write_images=True,
            image_path=img_dir,
            image_format="png"
        )
        
        # Simpan teks hasil konversi ke file .md
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(md_text)
            
        print(f"Selesai! File Markdown berhasil disimpan di: {md_path}")
        print(f"Gambar-gambar dari PDF berhasil diekstrak dan disimpan di: {img_dir}")
        
    except Exception as e:
        print(f"Terjadi kesalahan saat mengonversi PDF: {e}")

if __name__ == "__main__":
    # Path statis sesuai permintaan, atau bisa disesuaikan dengan input
    pdf_file = r"C:\Users\aqila\Downloads\3124600041_AQILA WISAM MADANI MA'MURRI_WAJ_DOCKER_MODUL_1-6 (1).pdf"
    
    # Tentukan output MD dan lokasi gambar
    output_md = r"c:\Kuliah\smt4\jaringan\WAJ\output_hasil_convert.md"
    output_image_dir = r"c:\Kuliah\smt4\jaringan\WAJ\gambar"
    
    if not os.path.exists(pdf_file):
        print(f"File PDF tidak ditemukan: {pdf_file}")
        print("Silakan sesuaikan path 'pdf_file' di script ini dengan lokasi PDF Anda.")
    else:
        convert_pdf_to_md(pdf_file, output_md, output_image_dir)
