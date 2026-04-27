# 🔐 Python Port Scanner

## 📌 Description

A Python-based port scanner that detects open ports on a target system using TCP connections. This tool uses multithreading for faster scanning and supports custom port ranges with basic service detection.

---

## 🚀 Features

* 🔍 Scans user-defined port ranges
* ⚡ Multithreaded scanning for faster performance
* 🔐 Detects open ports using TCP connection
* 🌐 Identifies common services (HTTP, SSH, etc.)
* ❌ Handles invalid host errors
* 📊 Clean and readable output

---

## 🧠 How It Works

1. User enters a target (IP address or domain)
2. Domain is resolved into an IP address using DNS
3. User provides a port range (start and end)
4. The scanner attempts TCP connections on each port
5. Open ports are displayed with service names

---

## 🛠️ Technologies Used

* Python
* Socket Programming
* Multithreading (`concurrent.futures`)

---

## ▶️ How to Run

### Step 1: Download the Project

Download or clone the repository:

```bash
git clone https://github.com/your-username/port-scanner.git
cd port-scanner
```

### Step 2: Run the Program

```bash
python port_scanner.py
```

---

## 🧪 Sample Input

```
Enter target: scanme.nmap.org
Enter start port: 20
Enter end port: 100
```

---

## 📌 Sample Output

```
[OPEN] Port 22 → SSH
[OPEN] Port 80 → HTTP
```

---

## ⚠️ Disclaimer

This tool is created for educational purposes only.
Only scan systems you own or have permission to test.

---

## 🔮 Future Improvements

* Save results to CSV file
* Add graphical user interface (GUI)
* Implement advanced scanning techniques
* OS detection and banner grabbing

---

## 👨‍💻 Author

Sanjay
