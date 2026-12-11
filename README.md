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
works. Instructions below.

- **Attacker:** [Kali Linux](https://www.kali.org/get-kali/). Download the
  prebuilt **Virtual Machine** image for VirtualBox or VMware (x86), or the
  **Apple Silicon (ARM64)** image to run under [UTM](https://mac.getutm.app/)
  on a Mac. Default credentials are `kali` / `kali`.
- **Target:** [Metasploitable 3](https://github.com/rapid7/metasploitable3).
  Follow the project's [quick start](https://github.com/rapid7/metasploitable3#quick-start).
  Metasploitable 3 is x86 only, so on Apple Silicon run it on a hosted/cloud
  x86 host instead (or use option A/B).

> The rest of this file covers the VirtualBox (option C) setup. If you picked
> option A or B you can skip straight to the [Wiki](https://github.com/melkir/hacking-workshop/wiki/1.-Information-Gathering).

## Configuration

> VirtualBox

In order to enable the communication between your virtual machines we'll configure a NAT Network.

`Virtual Box` >> `Preferences...` >> `Network` >> `[+] Adds new NAT network` >> `OK`

> Kali Linux

`Kali-Linux-2021.1-vbox-amd64` >> `Settings` >> `Network` >> `Attached to: NAT Network` >> `OK`

Click on the `Show` button, on the login screen enter the following credentials:

```
login: kali
password: kali
```

> ⚠️ The `q` key on a `azerty` keyboard corresponds to the `a` key on a `qwerty` keyboard.

From a terminal, you can now change the keyboard to `azerty` if you're using a French keyboard

```sh
$ setxkbmap fr
$ sudo dpkg-reconfigure keyboard-configuration
```

Choose the following options:

- Generic 105-key (Intl) PC
- Other
- French
- The default for the keyboard layout
- No compose key

To retrieve the IP address of the machine use the following command:

```
$ ip -4 addr
...
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    inet 10.0.2.4/24 brd 10.0.2.255 scope global dynamic
```

> Metasploitable 3

`Metasploitable3-ub1404` >> `Settings` >> `Network` >> `Attached to: NAT Network`

You might also want to increase the display scale factor:

`Settings` >> `Display` >> `Scale Factor: 300%` >> `OK`

Once this is done you can click on the `Show` button

```sh
metasploitable3-ub1404 login: vagrant
password: vagrant
```

Configure the keyboard in French if needed:

```sh
$ sudo loadkeys fr
$ sudo dpkg-reconfigure keyboard-configuration
```

Choose the following options:

- Generic 105-key (Intl) PC
- French
- French
- The default for the keyboard layout
- No compose key

As previously, to retrieve the IP address of the machine use the following command:

```
$ ip -4 addr
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    inet 10.0.2.15/24 brd 10.0.2.255 scope global eth0
```

You are ready to take up the challenge, head over to the [Wiki](https://github.com/melkir/hacking-workshop/wiki/1.-Information-Gathering) 💻

**SSH (Optionnal)**

The OpenSSH client ships with Windows 10/11 and macOS by default, so `ssh` is
usually already available. If it is missing on Windows, follow Microsoft's
instructions [here](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse).

Then, you can configure port-forwarding (only required over NAT Network) in order to access to access remotly to the virtual machine terminal using your host machine.

`Virtual Box` >> `Preferences...` >> `Network` >> `NatNetwork` >> `Port Forwarding`

| Name        | Protocol | Host IP   | Host Port | Guest IP  | Guest Port |
| ----------- | -------- | --------- | --------- | --------- | ---------- |
| SSH Kali    | TCP      | 127.0.0.1 | 2522      | 10.0.2.4  | 22         |
| SSH Ubuntu  | TCP      | 127.0.0.1 | 2523      | 10.0.2.15 | 22         |
| SSH Windows | TCP      | 127.0.0.1 | 2524      | 10.0.2.5  | 22         |

<br />

Open **Kali Linux** and access to the terminal

```
$ sudo systemctl start ssh.socket
$ sudo systemctl enable ssh.socket
```

Open a terminal of your **HOST** machine:

> Kali Linux

```
$ ssh -p 2522 kali@127.0.0.1
```

> Metasploit

```
$ ssh -p 2523 vagrant@127.0.0.1
```

> Windows

```
$ ssh -p 2524 vagrant@127.0.0.1
```

In order to avoid having to type the password for each SSH connection you can register your host machine as a trusted machine with Kali Linux and Metasploitable.

1. Open a terminal (Powershell on Windows) and generate a new SSH keypair using the `ssh-keygen` command:

```
$ ssh-keygen
```

The program will ask you for a passphrase and a location where to save the new key. Using the suggested default path is recommended because all other tools will look for it there.

2. Copy your public key to Kali Linux and Ubuntu machines:

> Windows instructions

```
> type $env:USERPROFILE\.ssh\id_rsa.pub | ssh -p 2522 kali@127.0.0.1 "cat >> .ssh/authorized_keys"
```

```
> type $env:USERPROFILE\.ssh\id_rsa.pub | ssh -p 2523 vagrant@127.0.0.1 "cat >> .ssh/authorized_keys"
```

> Mac instructions

```
$ ssh-copy-id -i ~/.ssh/id_rsa.pub -p 2522 kali@127.0.0.1
```

```
$ ssh-copy-id -i ~/.ssh/id_rsa.pub -p 2523 vagrant@127.0.0.1
```

**SSH Config (Optionnal)**

Create aliases for hosts so that `ssh -p 2522 kali@127.0.0.1` becomes `ssh kali`.

```
# filename: .ssh/config

Host kali
    User kali
    HostName 127.0.0.1
    Port 2522

Host ubuntu
    User vagrant
    HostName 127.0.0.1
    Port 2523

Host windows
    User vagrant
    HostName 127.0.0.1
    Port 2524
```

**Host (Optionnal)**

As we will often use IP addresses of machines through the workshop, you can also configure the hosts file to use aliases on the Kali Linux machine.

```
$ ssh -p 2522 kali@127.0.0.1
$ sudo vim /etc/hosts
```

Add these two lines to the file

```
10.0.2.15       ubuntu
10.0.2.5        windows
```
