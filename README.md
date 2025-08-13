# track_it

**track_it** is a Python-based educational network mapping tool, inspired by traceroute, designed to help understand the process of discovering network paths and topology.  
It actively sends ICMP/UDP packets with a tampered TTL (Time To Live) value to gather hop-by-hop information on the route to a target.

This is a **study project** aimed at learning low-level networking concepts and packet handling in Python.

> ⚠ **Status:** Under active development.  
> Not all planned features are implemented yet.

---

## Features

- Interactive and normal modes
- Sends ICMP/UDP packets with custom TTL values
- Parses responses to identify network hops
- Stores results for later analysis
- Modular design for easy extension
- Built entirely with Python standard libraries (no external dependencies)

---

## Project Structure

| Module | Purpose |
| ------ | ------- |
| `track_it.py` | Main dispatcher; manages program flow and mode selection (interactive or normal) |
| `interactive.py` | Handles interactive user input and validation |
| `normal_mode.py` | Collects required parameters in normal mode |
| `parameters.py` | Defines the `parameters` class to store tracking configuration |
| `send_recv.py` | Sends crafted packets and listens for replies |
| `unpack.py` | Extracts ICMP type and code from raw packet data |
| `print_response.py` | Displays and stores hop results (IP, RTT, TTL) |
| `store_data.py` | Saves scan results to a timestamped file |
| `bye_bye.py` | Prints exit message and shuts down gracefully |

---

## How It Works

1. **Mode Selection**
   - On startup, the user chooses between interactive and normal mode.
   - Interactive mode (`interactive.py`) prompts for and validates each input step-by-step.
   - Normal mode (`normal_mode.py`) requests all parameters in one go.

2. **Parameter Setup**
   - The `parameters` class stores all target and protocol settings.
   - Protocol choice determines whether ICMP or UDP is used.

3. **Packet Transmission**
   - `send_recv.py` sends packets with incrementing TTL values.
   - After each send, it waits for a reply (or timeout) from the hop.

4. **Response Processing**
   - `unpack.py` extracts ICMP type and code from the reply.
   - `print_response.py` formats and prints the hop data.

5. **Result Storage**
   - `store_data.py` saves results to a text file named after the target and date.

6. **Exit**
   - `bye_bye.py` prints a farewell message and closes the program.

---

## Requirements

- **Python**: 3.10+
- **Privileges**:
  - Administrative/root permissions (required for sending raw packets)

---

## Usage

From the project root directory:

```bash
python track_it.py
```

Interactive steps (in interactive mode):
1. Enter the target IP or hostname
2. Choose protocol (ICMP or UDP)
3. Start the trace and view results

---

## Planned Features

- Additional packet types for testing
- Improved result visualization
- Export to more formats (JSON, CSV)
- Error handling improvements

---

## Disclaimer

This tool is for **educational and testing purposes only**.  
Do **not** use it without explicit authorization.  
The author assumes no liability for misuse.

---

## License

**Educational & Non-Commercial License**

Copyright (c) 2025 [Your Name]

Permission is hereby granted to use, copy, modify, and distribute this software and its documentation for **personal, educational, or research purposes only**, provided that:
- The original copyright notice and this license are retained in all copies.
- **Commercial use of any kind is strictly prohibited**.
- Redistribution or incorporation into proprietary software is not allowed.
- Any modified versions must also comply with these terms and remain under this license.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
