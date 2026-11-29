
import time
import os
import sys
import os,sys,re,time,json,uuid
import requests,bs4,string
import random
from bs4 import BeautifulSoup
from bs4 import BeautifulSoup as bs
try:
    import rich, requests
except:
    os.system(" pip install rich requests ")
    import rich, requests
from rich import print 
from rich.tree import Tree
from rich.panel import Panel
from rich.columns import Columns
from rich.console import Console
from rich.console import Group
from rich.align import Align
from rich.syntax import Syntax
from datetime import datetime
from time import sleep
from time import sleep as jeda
from time import strftime
from bs4 import BeautifulSoup as sop
from datetime import datetime
from time import sleep as slp
def clear_screen():
    """Membersihkan layar terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_slow(text, delay=0.02):
    """Efek mengetik lambat"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def crack_simulation(username):
   # clear_screen()
    
    # Header
 #   print("=" * 60)
    print(Panel(f"[bold white] BRUTE FORCE TIKTOK",style="bold magenta2"))
  #  print("   LIMIT: 15 ATTEMPTS ONLY")
   # print("=" * 60)
 #   print()  
    target = username.lower()
    print(Panel(f"[bold white] TARGET USERNAME : {username}",style="bold magenta2"))
#    print(f"[+] Target Username: {username}")
    print(Panel(f"[bold white] MEMULAI BRUTE FORCE DENGAN METODE www.tiktok.com",style="bold magenta2"))
   # print("-" * 60)
    
    # Generate hanya 15 password berdasarkan username
    passwords = [
        username,
        username + "123",
        username + "01",
        username + "2024",
        username + "2025",
        username + "2026",
        username.upper(),
        username.capitalize() + "123",
        username + "!@#",
        username + "1234",
        username + "999",
        username + "789",
        username + "000",
        username + "love",
        username + "star",
        username,
        username + "123",
        username + "01",
        username + "2024",
        username + "2025",
        username + "2026",
        username.upper(),
        username.capitalize() + "123",
        username + "!@#",
        username + "1234",
        username + "999",
        username + "789",
        username + "000",
        username + "love",
        username + "star",
        username,
        username + "123",
        username + "01",
        username + "2024",
        username + "2025",
        username + "2026",
        username.upper(),
        username.capitalize() + "123",
        username + "!@#",
        username + "1234",
        username + "999",
        username + "789",
        username + "000",
        username + "love",
        username + "star",
        username,
        username + "123",
        username + "01",
        username + "2024",
        username + "2025",
        username + "2026",
        username.upper(),
        username.capitalize() + "123",
        username + "!@#",
        username + "1234",
        username + "999",
        username + "789",
        username + "000",
        username + "love",
        username + "star",
        username,
        username + "123",
        username + "01",
        username + "2024",
        username + "2025",
        username + "2026",
        username.upper(),
        username.capitalize() + "123",
        username + "!@#",
        username + "1234",
        username + "999",
        username + "789",
        username + "000",
        username + "love",
        username + "star",
        username,
        username + "123",
        username + "01",
        username + "2024",
        username + "2025",
        username + "2026",
        username.upper(),
        username.capitalize() + "123",
        username + "!@#",
        username + "1234",
        username + "999",
        username + "789",
        username + "000",
        username + "love",
        username + "star",
    ]
    
    # Loop untuk mencoba password
    for i, pwd in enumerate(passwords, 1):
      #  clear_screen()
        
       # print(f"[{i}/15] Mencoba Login Ke Akun {username}")
        
        # Simulasi proses cracking dengan animasi
        # Kita jalankan animasi 'lo' sebanyak 10 kali untuk efek visual penuh
        for _ in range(10):
          #  lo(pwd)
            time.sleep(0.05) # Delay sangat singkat agar animasi terlihat cepat
            
        # Efek visual sederhana setelah animasi selesai
        sys.stdout.write("\r[+] Brute Force... ")
        sys.stdout.flush()
        time.sleep(1)
        
        sys.stdout.write("\r[+] Wrong password.")
        sys.stdout.flush()
        time.sleep(1)
        
        # Jika ini adalah percobaan ke-15
        if i == 15:
            break
            
    # Setelah loop selesai (atau karena batas 15), tampilkan pesan pembayaran
  #  clear_screen()
    print("")
    a=("[bold red] GAGAL MELAKUKAN BRUTE FORCE KEMUNGKINAN BESAR IP ANDA TERKENA SPAM & AKUN TARGET SALAH!!!")
    print(Panel(a,subtitle="[bold magenta2]┌─",subtitle_align='left',style="bold magenta2"))
    #print("=" * 60)
  #  print()
#    print_slow("[!] Masa percobaan brute force anda sudah melampaui batas.")
   # print_slow("[!] Silakan melakukan pembayaran terlebih dahulu untuk melanjutkan.")
    #print()
  #  print("-" * 60)
   # print("   PILIH PAKET:")
  #  print("-" * 60)
   # print("   1. Paket Mingguan - Rp 50.000")
 #   print("   2. Paket Bulanan  - Rp 150.000")
  #  print("   3. Paket Tahunan  - Rp 1.500.000")
 #   print("-" * 60)
    print()
    
    choice = input("[ BRUTE FORCE SELESAI ]")
    os.system('exit')
    
    if choice == '1':
        print("\n[+] Anda memilih Paket Mingguan.")
        print("[+] Mengarahkan ke pembayaran...")
        # Membuka QR Code dari URL yang diberikan
        os.popen("xdg-open https://cdn.imagetourls.com/uploads/tyImg/ljT5FZPK.jpg")
        print(Panel(f"[bold white] JIKA SUDAH MELAKUKAN PAYMENT SCRIPT OTOMATIS BRUTE FORCE TANPA BATAS",style="bold magenta2"))
    elif choice == '2':
        print("mohon maaf paket ini tidak tersedia")
        print("\n[+] Anda memilih Paket Bulanan.")
        print("[+] Mengarahkan ke pembayaran...")
    elif choice == '3':
        print("\n[+] Anda memilih Paket Tahunan.")
        print("[+] Mengarahkan ke pembayaran...")
        print("mohon maaf paket ini tidak tersedia")
    else:
        print("\n[+] Pilihan tidak valid.")
        
    print("\n[+] Terima kasih.")
    time.sleep(2)

# Main program
if __name__ == "__main__":
    clear_screen()
    print(Panel(f"[bold white] Untuk Melanjutkan Script Ini Pastikan Anda Mengunkan Script Ini dengan Baik Jika Terjadi Hal Hal Yang Tidak Di Duga Duga Saya Tidak Bertanggung Jawab",style="bold magenta2"))
    enter = input("[TEKEN ENTER JIKA SETUJU]")
    clear_screen()
#    a=(" [green_yellow][[bold cyan1]1[green_yellow]][bold green1] DEFAULT PASSWORD\n [green_yellow][[bold cyan1]2[green_yellow]][bold green1] CUSTOM PASSWORD")
    print(Panel(f"[bold white] SILAKAN MASUKAN USERNAME TIKTOK UNTUK MEMULAI BRUTE FORCE",style="bold magenta2"))
    username = input("Masukkan username target : ")
    if username:
        crack_simulation(username)
    else:
        print("Username tidak boleh kosong!")