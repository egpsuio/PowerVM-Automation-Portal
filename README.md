</> Markdown

# ⚡ PowerVM Automation Portal (PVMAP)

Built by an IBM Power Administrator, designed for IBM Power Administrators.

# ⚡ PowerVM Automation Portal (PVMAP)

Modern automation portal for IBM Power Systems administration.

![PVMAP Dashboard](assets/screenshots/dashboard.png)

A modern web administration portal for **IBM Power Systems**, focused on simplifying the management and automation of PowerVM environments.

> **Current Version:** v0.2.0-alpha

---

## 📖 About

PowerVM Automation Portal (**PVMAP**) is an administration tool designed for IBM Power environments.

The project was born from the daily operational needs of IBM Power administrators who require a lightweight, practical, and extensible platform to automate repetitive tasks without relying on large management suites.

PVMAP is developed using **Python** and **Flask**, communicating directly with the **IBM Hardware Management Console (HMC)** through secure SSH commands.

---
## Why PVMAP?

PVMAP was born from years of administering IBM Power Systems in production environments.

During that time, many repetitive operational tasks required manual intervention through the HMC.

The goal of this project is to provide a modern, lightweight and extensible automation portal focused on IBM Power administrators.

---

## ✨ Current Features

- ✅ Power On LPAR
- ✅ Power Off LPAR
- ✅ Restart LPAR
- ✅ Display all LPARs
- ✅ General information panel
- ✅ CPU & Memory information
- ✅ Managed System dashboard
- ✅ Modular Flask architecture
- ✅ Responsive web interface

---

## 🛠 Technologies

| Technology | Description |
|------------|-------------|
| Python 3 | Main programming language |
| Flask | Web Framework |
| HTML5 | User Interface |
| CSS3 | Styles |
| SSH | Communication with HMC |
| IBM HMC CLI | PowerVM management |

---

## 📂 Project Structure

```text
PowerVM-Automation-Portal/

├── app/
├── config/
├── docs/
├── logs/
├── tests/
├── README.md
├── requirements.txt
└── app.py
```

---

## 🚀 Roadmap

- [x] LPAR Power Control
- [x] LPAR Information
- [x] CPU & Memory Panel
- [x] Dashboard UI

Next versions:

- [ ] LPAR Profile Management
- [ ] Create LPAR
- [ ] Delete LPAR
- [ ] Virtual Storage Management
- [ ] Virtual Network Management
- [ ] NIM Integration
- [ ] IBM Storage Integration
- [ ] Monitoring Dashboard

---

## 📄 License

This project is currently under development.

License will be defined before the first production release.

## Security

This project does not store HMC credentials in the repository.

Create a local configuration file:

```text
config/config_local.py
```

using the template:

```text
config/config_local.example.py
```

and configure your own HMC credentials.

## License

This project is licensed under the Apache License 2.0. See the `LICENSE` file for details.