# Docker lab (no VirtualBox)

A zero-cost local lab that runs on **any CPU, including Apple Silicon** — no
VirtualBox, no `.ova` files. It brings up two containers on a private network:

| Container | Role     | Image                                      | IP           | Login               |
| --------- | -------- | ------------------------------------------ | ------------ | ------------------- |
| `ms3`     | target   | `stmodanscs/metasploitable3-ub1404` (x86)  | `172.30.0.12`| `msfadmin:msfadmin` |
| `kali`    | attacker | `kalilinux/kali-rolling`                   | `172.30.0.99`| —                   |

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

Attach to the attacker box and run the workshop tools from there:

```sh
docker exec -it kali bash
# inside kali:
apt update && apt install -y nmap metasploit-framework
nmap -sV 172.30.0.12
```

Stop and remove everything with `docker-compose down`.

## What works, and what doesn't

Verified working against the emulated target: host discovery, `nmap`
(`-sV`, `-A`, NSE scripts), service enumeration, the SSH brute force,
and the web-application chapter (Drupal, phpMyAdmin, the `payroll_app`).
The target ships the same services and the same Star-Wars user accounts
as the VirtualBox VM, so `nmap -sV` output matches the wiki.

> ⚠️ **Memory/`/proc`-based exploits do not fire on an emulated target.**
> The flagship ProFTPD `mod_copy` RCE reads `/proc/self/cmdline`, which
> under x86 emulation returns the emulator's argv instead of the injected
> payload. The Windows exploits (EternalBlue, BlueKeep) need a real
> Windows x86 target that isn't part of this Docker lab at all.
> For those chapters use a hosted lab (TryHackMe / Hack The Box) or a real
> x86 VM — see the main [README](../README.md#choose-your-lab).

## Enabling more services

The target entrypoint gates services behind environment variables. The
compose file turns on FTP, HTTP, SSH and SMB; add `SQL: "yes"`,
`IRC: "yes"`, `CUPS: "yes"` or `ROOT: "yes"` under `environment:` to start
MySQL, UnrealIRCd, CUPS, or to enable the root account.
