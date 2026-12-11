# VirtualBox setup (local VMs)

This is the full setup for **option C** of the [README](../README.md#choose-your-lab):
Kali Linux and Metasploitable 3 as local virtual machines. It's the only local
option where every exploit in the wiki works, but the x86 images need an
Intel/AMD host (on Apple Silicon, use option A or B instead).

Download the images first:

- **Kali Linux** — the prebuilt VM image from [kali.org/get-kali](https://www.kali.org/get-kali/). Default login: `kali` / `kali`.
- **Metasploitable 3** — follow the [quick start](https://github.com/rapid7/metasploitable3#quick-start). Default login: `vagrant` / `vagrant`.

## Network

Put both VMs on the same **NAT Network** so they can talk to each other.

1. Create the network: `VirtualBox` → `Preferences…` → `Network` → `[+] Add new NAT network` → `OK`.
2. For **each** VM: `Settings` → `Network` → `Attached to: NAT Network` → `OK`.

Find a VM's IP address from its terminal:

```
$ ip -4 addr
    inet 10.0.2.4/24 ...      # Kali
    inet 10.0.2.15/24 ...     # Metasploitable 3
```

In this workshop, Kali is usually `10.0.2.4`, the Ubuntu target `10.0.2.15`, and the Windows target `10.0.2.5`.

## French keyboard (optional)

> ⚠️ On an `azerty` keyboard the `q` key types `a` on the default `qwerty` layout.

On **Kali**: `setxkbmap fr`, then `sudo dpkg-reconfigure keyboard-configuration`.
On **Metasploitable**: `sudo loadkeys fr`, then `sudo dpkg-reconfigure keyboard-configuration`.

Pick *Generic 105-key (Intl) PC* → *French* → defaults → *No compose key*.

## SSH access from your host (optional)

Working from your host's terminal is nicer than the VM window. Over a NAT
network you reach the VMs through **port forwarding**:
`VirtualBox` → `Preferences…` → `Network` → `NatNetwork` → `Port Forwarding`.

| Name        | Protocol | Host IP   | Host Port | Guest IP  | Guest Port |
| ----------- | -------- | --------- | --------- | --------- | ---------- |
| SSH Kali    | TCP      | 127.0.0.1 | 2522      | 10.0.2.4  | 22         |
| SSH Ubuntu  | TCP      | 127.0.0.1 | 2523      | 10.0.2.15 | 22         |
| SSH Windows | TCP      | 127.0.0.1 | 2524      | 10.0.2.5  | 22         |

Start SSH on Kali, then connect from your host:

```
# on Kali
$ sudo systemctl enable --now ssh.socket

# from your host
$ ssh -p 2522 kali@127.0.0.1        # Kali
$ ssh -p 2523 vagrant@127.0.0.1     # Metasploitable 3
```

> The OpenSSH client ships with Windows 10/11 and macOS. If it's missing on Windows, see [Microsoft's install guide](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse).

### Skip the password prompt (optional)

Copy your public key to the VMs so you don't type a password each time:

```
# macOS / Linux host
$ ssh-copy-id -p 2522 kali@127.0.0.1
$ ssh-copy-id -p 2523 vagrant@127.0.0.1

# Windows (PowerShell)
> type $env:USERPROFILE\.ssh\id_rsa.pub | ssh -p 2522 kali@127.0.0.1 "cat >> .ssh/authorized_keys"
```

(Run `ssh-keygen` first if you don't have a key yet.)

### Shorter commands (optional)

Add host aliases to `~/.ssh/config` so `ssh -p 2522 kali@127.0.0.1` becomes just `ssh kali`:

```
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

And on Kali, map the target IPs to names in `/etc/hosts`:

```
10.0.2.15       ubuntu
10.0.2.5        windows
```

---

Set up? Head over to the [Wiki](https://github.com/melkir/hacking-workshop/wiki/1.-Information-Gathering) to start. 💻
