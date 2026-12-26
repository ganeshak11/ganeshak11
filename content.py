"""Everything the cards say, once, for both themes. Change the words here, then run: python3 build.py all"""

ROLE = "Systems engineer · Cloud · DevOps"
LEDE = "One user, many machines: my phone and laptops as one system, no cloud."
CITY = "Mysuru, India"
SITE = "ganeshangadi.online"
BUILDING = "Fortis"
LANGS_SHORT = "Rust · Kotlin · Linux"

HEADERS = [
    ("01", "whoami", "About me"),
    ("02", "cat fortis/README.md", "Fortis Ecosystem"),
    ("03", "experience", "Experience"),
    ("04", "ls ~/dev", "Projects"),
    ("05", "cat stack.conf", "Stack"),
    ("06", "ls blog/", "Writing"),
    ("07", "gh stats", "On GitHub"),
    ("08", "contact", "Get in touch"),
]

# ---- the terminal / system card. {theme} and {uptime} are filled in.
SPECS = [
    ("OS", "Ubuntu 26.04.1 LTS"),
    ("Host", "Vostro 15 3515"),
    ("Kernel", "7.0.0-44-generic"),
    ("Uptime", "{uptime}"),
    ("DE", "KDE Plasma 6 · {theme}"),
    ("Shell", "bash · kitty"),
    ("IDE", "VS Code, Vim"),
    ("Languages", "Rust, Kotlin, TypeScript, Python, Bash"),
    ("Building", "Fortis Ecosystem, Frost"),
]
STATUS = [("Status", "Active"), ("Memory", "Reserved for Few"), ("Disk", "Full, yet Empty"), ("Phone", "linked over Tailscale")]
INFRA = [("Pipeline", "Healthy"), ("Containers", "Running"), ("Infra", "Synced")]
MOTTO = "Infrastructure isn't magic."

# ---- Fortis
FORTIS = {
    "kicker": "Flagship · since July 2026 · open source",
    "repo": "Fortis-OS/fortis-ecosystem",
    "size": "~13k Rust · ~9.7k Kotlin · 9 components",
    "title": "Fortis Ecosystem",
    "lede": "A password vault, autofill, fingerprint sudo and laptop remote for my Android phone and Linux laptops. "
            "Over Tailscale, no cloud. The docs are the specification: the code has to follow them, and a broken MUST rule blocks a release.",
    "nodes": [
        ("fortis-mobile", "Kotlin · Compose: vault, autofill, sudo, remote, webcam"),
        ("fortis-agent", "Rust daemon: REST on 127.0.0.1 and the tailnet, IPC socket"),
        ("desktop · cli", "Tauri app and a terminal client"),
    ],
    "links": ["Tailscale", "IPC"],
    "features": [
        ("Encrypted vault + autofill", "SQLCipher vault on the laptop, an encrypted copy on the phone, autofill on both."),
        ("Fingerprint-approved sudo", "A Rust PAM module asks the phone and checks its signature against a root-owned key."),
        ("TOTP codes", "2FA codes on both devices, generated from the same encrypted vault."),
        ("Laptop remote", "Files, actions, notifications and keyboard/mouse from the phone, behind a fresh fingerprint."),
        ("Phone as webcam", "Streams only on the phone's Tailscale address, to the paired laptop."),
        ("Encrypted backups", "Hard-linked snapshots on a systemd timer, with an off-site copy on the phone."),
    ],
    "primitives": ["Argon2id", "HKDF-SHA-256", "SQLCipher 4", "XChaCha20-Poly1305", "ECDSA P-256", "RFC 6238 TOTP"],
}

# ---- experience: badge, title, where and when, what, tags, (quote, who)
EXPERIENCE = [
    ("FOUNDING SDE", "Founding Software Engineer (Intern) · Vaniger", "Kridtech Corp. · Jul – Oct 2026",
     "Kept a live conversational sales and telephony SaaS deployed for 2+ months across a GCP VM (Node.js, Nginx, PM2) and Vercel. "
     "Built the GitHub Actions pipelines with zero-downtime restarts, browser WebRTC calling over a Telnyx SIP bridge, live AI coaching "
     "on Deepgram dual-channel streams and an atomic PostgreSQL billing ledger.",
     ["WebRTC", "Telnyx", "Deepgram", "Node.js", "PostgreSQL", "CI/CD", "GCP", "Next.js"],
     ("If circumstances permitted, I would gladly retain Ganesh as a full-time member of our engineering team.",
      "Rananjay Kandamwar, Co-Founder & CEO, Kridtech")),
    ("1ST PLACE", "MCP-Based Systems Engineering Hackathon", "Open Innovation · Apr 2026",
     "Built an MCP server around an Indian Sign Language translator so AI assistants can use it. Focused on the integration layer, not on reinventing the tool.",
     ["MCP", "Python", "Protocol design"], None),
    ("INTERNSHIP", "AI & Machine Learning Intern", "Artsy Technologies · May – Jun 2026",
     "Python machine-learning projects with the engineering team, turning models into deployable components.",
     ["Python", "AI/ML"], None),
]

# ---- projects: file name, name, status, state (done | going | hobby), tagline, points, stack
PROJECTS = [
    ("frost", "Frost", "Daily driver", "done",
     "A dark glass KDE Plasma 6 desktop and an Android launcher that work as one machine.",
     ["Generated theme, boot to editor: GRUB to VS Code", "Island, Spotlight, widgets; phone synced over Tailscale"],
     ["Plasma 6", "QML", "Python", "Kotlin"]),
    ("fortisos", "FortisOS", "In design", "going",
     "One user, many machines: a personal distributed OS layer.",
     ["Op-log metadata engine, encrypted chunk store", "Deterministic fault simulator, power-cut crash tests"],
     ["Rust", "Distributed systems"]),
    ("fortis-tools", "Fortis-Tools", "On npm", "done",
     "Small CLIs: fortis-share (AirDrop for Linux to Android) and healthcheck.",
     ["Files, screenshots, clipboard to the phone; QR fallback", "DNS, SSL, HTTP/2, headers, SPF/DMARC; JSON for CI"],
     ["TypeScript", "Node.js", "Tailscale"]),
    ("mysurubus", "MY(suru) BUS", "Tested", "going",
     "Real-time bus tracking and fleet management: four apps, one backend.",
     ["Socket.io rooms per bus; offline-first driver app", "Geofenced stops; trigram route search"],
     ["Node.js", "PostgreSQL", "React Native", "Next.js"]),
    ("mechkeys", "mechkeys", "Hobby", "hobby",
     "Mechanical keyboard sounds for any keyboard, with no lag.",
     ["Samples decoded once, mixed in memory", "Daemon over a Unix socket, per-key packs"],
     ["Rust", "evdev", "rodio"]),
    ("devcard", "DevCard", "On npm", "done",
     "npx ganeshak11: my business card in the terminal.",
     ["Interactive palette, QR code to the portfolio", "And a duck you can summon"],
     ["TypeScript", "Node.js", "Inquirer"]),
    ("fortis-observe", "FortisObserve", "Deployed", "done",
     "Privacy-first telemetry and command centre for my site.",
     ["TOTP and WebAuthn at the edge", "Live 3D globe of connections"],
     ["Next.js", "Supabase", "WebGL"]),
    ("fortis-ci", "Fortis-CI", "~80%", "going",
     "Deployment observability: pipelines as a graph, RCA and rollback.",
     ["Idempotent webhook ingestion, health polling", "One-click rollback from the dashboard"],
     ["TypeScript", "Neo4j", "GitHub Actions"]),
]

STACK = [
    ("SYSTEMS & SECURITY", ["Rust", "Linux PAM", "systemd", "Unix sockets", "Tailscale / WireGuard", "SQLCipher", "Argon2id", "Android Keystore"]),
    ("CLOUD & INFRA", ["Linux", "Nginx", "GCP", "AWS EC2", "Docker", "Compose", "Terraform", "Kubernetes"]),
    ("CI/CD & RELEASE", ["GitHub Actions", "Vercel", "PM2", "Git (rebase, cherry-pick, tags)", "Bash"]),
    ("BACKEND", ["Node.js", "Express", "PostgreSQL", "Redis", "Neo4j", "Socket.IO", "MCP"]),
    ("APPS & DESKTOP", ["Kotlin", "Jetpack Compose", "Tauri", "Next.js", "React Native", "QML / KDE Plasma"]),
    ("LANGUAGES", ["Rust", "Kotlin", "TypeScript", "Python", "Bash", "C", "C++", "Java"]),
]

FOOTER = {
    "title": "Infrastructure isn’t magic.",
    "line": "It’s thousands of engineering decisions and their trade-offs.",
    "status": "open to roles in systems, cloud, DevOps/SRE",
    "note": "email is the fastest way to reach me",
}
