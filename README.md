# Security Workshop

This workshop is inspired from the [Complete Ethical Hacking Bootcamp: Zero to Mastery](https://www.udemy.com/course/complete-ethical-hacking-bootcamp-zero-to-mastery/) course.

> Learn Ethical Hacking + Penetration Testing! Use real techniques by black hat hackers then learn to defend against them!

Presentation PDF: https://drive.google.com/file/d/1INQJDxII_ktZ9v7_7kUisWQCjjjt-QfK/view?usp=sharing

Wiki: https://github.com/melkir/hacking-workshop/wiki

> ⚠️ **Legal note:** only attack machines you own or are explicitly authorised to
> test. Everything here targets your own lab.

## Choose your lab

You need two things: an **attacker** box (Kali Linux) and a deliberately
**vulnerable target** (Metasploitable 3). There are three ways to get them, from
easiest to most faithful. Pick one.

| Option | Setup | Apple Silicon (M1–M4) | All exploits work? |
| --- | --- | --- | --- |
| **A. Hosted** (TryHackMe / Hack The Box) | Nothing — runs in the browser | ✅ | ✅ |
| **B. Docker** (this repo's `lab/`) | `docker-compose up` | ✅ (x86 target via emulation) | ⚠️ recon/web yes, memory exploits no |
| **C. Local VMs** (VirtualBox / VMware / UTM) | Download + import images | ⚠️ needs x86 images / UTM | ✅ |

### A. Hosted (no install, recommended to start)

The quickest way to get a Kali box and vulnerable targets today is a hosted
lab — you get a browser-based attacker machine and spin targets up on demand,
nothing to install, works on any laptop including Apple Silicon:

- [TryHackMe](https://tryhackme.com/) — guided rooms; search for *Metasploit*,
  *Blue* (EternalBlue) and *Vulnversity*. The in-browser "AttackBox" replaces Kali.
- [Hack The Box](https://www.hackthebox.com/) — a free tier plus the
  [Academy](https://academy.hackthebox.com/) for structured paths.
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) —
  free, best-in-class for the web chapter.

### B. Docker (free, local, Apple-Silicon friendly)

This repo ships a ready-made two-container lab (Kali + Metasploitable 3) that
runs on any CPU. See **[`lab/`](./lab)** for the one-command quick start. Good
for the information-gathering, scanning, vulnerability-analysis, SSH and
web-application chapters. Note that `/proc`- and memory-based exploits (the
ProFTPD `mod_copy` RCE, EternalBlue, BlueKeep) do **not** fire against an
emulated x86 target — use option A or C for those.

### C. Local VMs (full fidelity)

The original setup, and the only local option where every exploit in the wiki
works. Needs an x86 (Intel/AMD) host — on Apple Silicon, use option A or B.

- **Attacker:** [Kali Linux](https://www.kali.org/get-kali/) — the prebuilt VM image (`kali` / `kali`).
- **Target:** [Metasploitable 3](https://github.com/rapid7/metasploitable3) — see its [quick start](https://github.com/rapid7/metasploitable3#quick-start) (`vagrant` / `vagrant`).

Full walkthrough — NAT network, logins, keyboard, SSH from your host:
**[docs/virtualbox-setup.md](./docs/virtualbox-setup.md)**.

## Start the workshop

Once your lab is up, head to the **[Wiki](https://github.com/melkir/hacking-workshop/wiki/1.-Information-Gathering)** and work through the chapters in order. 💻
