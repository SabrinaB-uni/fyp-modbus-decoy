# Modbus/TCP Decoy vs Baseline Monitoring

Final-year project

## What it is

An isolated testbed that emulates a small water-treatment control network. It tests
whether adding logs from a decoy Modbus/TCP controller to Suricata-based network
monitoring improves the detection of reconnaissance, and how many false alerts it
causes during authorised activity.

## Folders

| Folder       | Contents                                                     |
| ------------ | ------------------------------------------------------------ |
| `testbed/`   | Emulated controllers, decoy, clients and Docker files        |
| `detection/` | Suricata rules, log parsing and the detection engine         |
| `scenarios/` | Reconnaissance and benign scenarios, and the scenario runner |
| `analysis/`  | Metrics, figures and results                                 |
| `tests/`     | pytest tests                                                 |
| `data/`      | Run outputs (not tracked in Git)                             |
| `docs/`      | Project notes                                                |

## Requirements

- Python 3.12
- Docker Desktop
- Wireshark

## Safety

All traffic stays inside an isolated Docker network with no published ports.
No real industrial systems or external networks are involved.
