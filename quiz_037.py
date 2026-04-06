import multiprocessing
import time
import os

def compress_video():
    """Task 1: Simulasi kompresi file media"""
    print(f"[Task 1] Memulai kompresi video pada PID: {os.getpid()}...")
    time.sleep(4) 
    print(f"[Task 1] Kompresi video selesai.")

def encrypt_data():
    """Task 2: Simulasi enkripsi keamanan tinggi"""
    print(f"[Task 2] Mengenkripsi data pengguna pada PID: {os.getpid()}...")
    time.sleep(2)
    print(f"[Task 2] Enkripsi data selesai.")

def send_notification():
    """Task 3: Simulasi pengiriman notifikasi jaringan"""
    print(f"[Task 3] Mengirim email alert ke Admin pada PID: {os.getpid()}...")
    time.sleep(1)
    print(f"[Task 3] Email berhasil terkirim.")

if __name__ == "__main__":
    print("=== Eksekusi Program Parallel Computing - NRP: 037 ===")
    print(f"Main Process PID: {os.getpid()}")
    print("------------------------------------------------------")
    
    start_time = time.time()

    process1 = multiprocessing.Process(target=compress_video)
    process2 = multiprocessing.Process(target=encrypt_data)
    process3 = multiprocessing.Process(target=send_notification)

    process1.start()
    process2.start()
    process3.start()

    process1.join()
    process2.join()
    process3.join()

    end_time = time.time()
    print("------------------------------------------------------")
    print(f"=== Seluruh Task Parallelism selesai dalam {end_time - start_time:.4f} detik ===")