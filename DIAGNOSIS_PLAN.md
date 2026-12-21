# Optional challenge: the help desk page does not open on a classmate's computer

Check in this order. Stop at the first step that fails and fix it before moving on.

**Key fact:** `localhost` always means *the computer you are typing on*. On the classmate's computer `http://localhost:8000` points to their own computer, where no server is running. They must use the server computer's IP address instead.

| Step | What to check | How | If it fails |
|---|---|---|---|
| 1. Connection | Are both computers on the same network (same Wi-Fi or lab LAN)? | Check Wi-Fi name; run `ping <server-IP>` from the classmate's computer | Join the same network. If ping fails, the network or a firewall is blocking the computers from reaching each other. |
| 2. IP address | Is the classmate using the right address? | On the server computer run `ipconfig` (Windows) or `ip a` (Linux) and read the IPv4 address, for example `192.168.1.20`. Classmate opens `http://192.168.1.20:8000` | Replace `localhost` with the server's IPv4 address. Do not use `127.0.0.1` either - it also means "this computer". |
| 3. Server | Is the web server running and reachable on that port? | On the server computer: is `python -m http.server 8000` still running in the terminal? Does `http://localhost:8000` work there? Is the port the same (8000)? Is the firewall allowing port 8000? | Start the server again (use `python -m http.server 8000 --bind 0.0.0.0` so it listens on all network interfaces) and allow Python / port 8000 through the firewall. |
| 4. HTTP status | If a page appears or an error is shown, what is the status code? | Open DevTools > Network on the classmate's computer and read the status | `200` = fine. `404` = wrong file name or path. `403` = permission problem. "Connection refused" or "timed out" = steps 1-3 (nothing is answering). |

Why this order: each step depends on the one before it. Without a connection there is no address to use; without the right address nothing reaches the server; without a running server there is no status code to read.
