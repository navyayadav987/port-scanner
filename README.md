# Python Multi-threaded Port Scanner 🖥️🔍

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)

A **simple, fast, multi-threaded TCP port scanner** built in Python.  
Designed for **educational purposes** to learn networking, scanning, and Python scripting.

---

## Features 🚀

- Scan a range of ports on any target IP  
- Multi-threaded scanning for faster results  
- Command-line interface using `argparse`  
- Saves open ports to a file (`scan_results.txt`) locally  
- Validates port range input  
- Modular and professional Python structure  

---

## Screenshot 🖼️

Below is an example of the scanner running (replace with your own screenshot):

![Port Scanner Demo](https://via.placeholder.com/600x300.png?text=Port+Scanner+Demo)

---

## Installation 💻

1. Clone the repository:

```bash
git clone https://github.com/navyayadav987/port-scanner.git
````

2. Navigate to the project folder:

```bash
cd port-scanner
```

3. Make sure Python 3 is installed:

```bash
python --version
```

---

## Usage ⚡

Run the scanner from the terminal:

```bash
python scanner.py -t <target_ip> -s <start_port> -e <end_port>
```

### Examples

Scan ports 1–100 on localhost:

```bash
python scanner.py -t 127.0.0.1 -s 1 -e 100
```

Scan only port 8080 on localhost:

```bash
python scanner.py -t 127.0.0.1 -s 8080 -e 8080
```

---

## Output 📄

* Prints open ports in terminal
* Saves results locally to `scan_results.txt` (not included in GitHub)

Example:

```
Scanning 127.0.0.1 from port 8080 to 8080...

Port 8080 is OPEN

Scan completed!
Results saved to scan_results.txt
```

---

## Disclaimer ⚠️

This tool is **for educational purposes only**.
Do **not scan networks or systems without permission**.
Unauthorized scanning is illegal and may result in severe consequences.

---

## Future Improvements 🔧

* Banner grabbing to detect running service
* Colored terminal output
* Custom thread and timeout settings via CLI
* Extended range scanning with subdomain integration

---

## Author 👩‍💻

**Navya Yadav**

* Aspiring Web Application Penetration Tester
* Bug Bounty Learner | DCJSP Certified
* Focused on Web Security, IDOR & Recon
* Building security tools with Python

[GitHub Profile](https://github.com/navyayadav987)

````

---

