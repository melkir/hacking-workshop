# Docker lab (no VirtualBox)

A zero-cost local lab that runs on **any CPU, including Apple Silicon** — no
VirtualBox, no `.ova` files. It brings up two containers on a private network:

| Container | Role     | Image                                      | IP           | Login               |
| --------- | -------- | ------------------------------------------ | ------------ | ------------------- |
| `ms3`     | target   | `stmodanscs/metasploitable3-ub1404` (x86)  | `172.30.0.12`| `msfadmin:msfadmin` |
| `kali`    | attacker | `kalilinux/kali-rolling`                   | `172.30.0.99`| —                   |

> ℹ️ The target's login is **`msfadmin:msfadmin`**, not the VM's `vagrant:vagrant`.

## Requirements

- Docker. On macOS/Windows: [Docker Desktop](https://www.docker.com/products/docker-desktop/),
  or on a Mac the lighter [Colima](https://github.com/abiosoft/colima)
  (`brew install colima docker docker-compose && colima start`).

The target image is x86_64 and runs through emulation on ARM hosts
(Apple Silicon). The first boot is slow; give the services ~60 seconds.

## Start

```sh
cd lab
docker-compose up -d          # or: docker compose up -d
```

The Kali base image is minimal, so install the tools the workshop uses the
first time you attach:

```sh
docker exec -it kali bash
# inside kali (once):
apt update && apt install -y nmap metasploit-framework exploitdb curl
nmap -sV 172.30.0.12
```

Stop and remove everything with `docker-compose down`.

## What's tested

I ran the workshop against this lab end to end. Working against the emulated
target (Meterpreter/shell obtained where relevant):

| Chapter | Step | Status |
| --- | --- | --- |
| 1 Information Gathering | `whois`, `nslookup`, `whatweb`, Sherlock | ✅ |
| 2 Scanning | `nmap` `-sn` / `-sV` / `-O` / `-A`, NSE | ✅ (`arp`/`netdiscover` don't apply — one network) |
| 3 Port Scanner | `portscanner.py` | ✅ |
| 4 Vulnerability Analysis | `nmap --script`, `searchsploit` | ✅ (install `exploitdb` for `searchsploit`) |
| 5 Exploitation | SSH brute force (`ssh_login`) | ✅ finds `msfadmin:msfadmin` — see note below |
| 6 Backdoor project | UnrealIRCd 3.2.8.1 backdoor | ✅ |
| 7 Payloads | `msfvenom` + WebDAV upload → shell | ✅ |
| 9.2 Web app | Shellshock (`mod_cgi`), Drupageddon, phpMyAdmin RCE | ✅ |

> **ssh_login note:** current Metasploit (6.5+) rejects `USER_AS_PASS` on its
> own — you must also give it a list to draw from. Set **both**
> `USER_FILE` and `PASS_FILE` (point them at the same file) and keep
> `USER_AS_PASS true`. This applies on the VM too, not just here.

## What does *not* work here

| Step | Why | Use instead |
| --- | --- | --- |
| ProFTPD `mod_copy` RCE (ch5) | Reads `/proc/self/cmdline`; x86 emulation returns the emulator's argv, not the payload | Hosted lab or x86 VM |
| EternalBlue, BlueKeep (ch5/8) | Need the **Windows** target, which isn't in this lab, and depend on exact memory layout | Hosted lab or x86 VM |
| Apache Continuum privesc (ch5) | The image doesn't start Continuum | x86 VM |
| Ruby-on-Rails creds leak (ch9.2) | The image's `readme_app` on port 3500 errors out | The DB creds are static — `root` / `sploitme` — so the phpMyAdmin exploit still works without this step |
| HTTPS project (ch9.1), Burp Shellshock VM (ch9.2) | Need a desktop/systemd VM, not a container | Kali VM |

For the Windows chapters and the full exploitation experience, use a hosted
lab (TryHackMe / Hack The Box) or a real x86 VM — see the main
[README](../README.md#choose-your-lab).

## Enabling more services

The compose file already turns on FTP, HTTP, SSH, SMB, SQL and IRC (SQL is
required for the Drupal / phpMyAdmin / payroll chapters, IRC for the
UnrealIRCd backdoor). Add `CUPS: "yes"` or `ROOT: "yes"` under `environment:`
if you want the CUPS service or the root account enabled too.
