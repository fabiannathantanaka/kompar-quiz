import threading
import time

sandera = threading.Lock()
uang_tebusan = threading.Lock()

def perampok():
    print("[Perampok] Menguasai sandera...")
    sandera.acquire()
    print("[Perampok] Sandera sudah di tangan")

    time.sleep(1)

    print("[Perampok] Meminta uang tebusan...")
    print("[Perampok] Menunggu uang diberikan oleh polisi...")
    uang_tebusan.acquire()
    print("[Perampok] Menerima uang dan melepas sandera")

    uang_tebusan.release()
    sandera.release()

def polisi():
    print("[Polisi] Menyiapkan uang tebusan...")
    uang_tebusan.acquire()
    print("[Polisi] Uang tebusan sudah siap")

    time.sleep(1)

    print("[Polisi] Meminta sandera dilepaskan...")
    print("[Polisi] Menunggu sandera dilepas oleh perampok...")
    sandera.acquire()
    print("[Polisi] Sandera berhasil diselamatkan")

    sandera.release()
    uang_tebusan.release()

t_perampok = threading.Thread(target=perampok)
t_polisi = threading.Thread(target=polisi)


t_perampok.start()
t_polisi.start()

t_perampok.join()
t_polisi.join()