<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,35:6d28d9,70:2563eb,100:06b6d4&height=220&section=header&text=AI%20Instagram%20Content%20Automation&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Prompt%20%E2%86%92%20Image%20%E2%86%92%20Approval%20%E2%86%92%20Publish&descSize=17&descAlignY=58">
  <img width="100%" alt="AI Instagram Content Automation" src="https://capsule-render.vercel.app/api?type=waving&color=0:06b6d4,35:2563eb,70:8b5cf6,100:f97316&height=220&section=header&text=AI%20Instagram%20Content%20Automation&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Prompt%20%E2%86%92%20Image%20%E2%86%92%20Approval%20%E2%86%92%20Publish&descSize=17&descAlignY=58">
</picture>

# 🤖 AI Instagram Content Automation

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2800&pause=700&color=22D3EE&center=true&vCenter=true&width=650&lines=%F0%9F%92%AC+Prompt+from+Telegram;%F0%9F%A7%A0+Enhanced+by+Groq+LLM;%F0%9F%8E%A8+Generated+by+Pollinations+AI;%E2%9C%85+Approved+by+a+human;%F0%9F%9A%80+Published+via+Meta+Graph+API">
  <img alt="Project capabilities" src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2800&pause=700&color=6D28D9&center=true&vCenter=true&width=650&lines=%F0%9F%92%AC+Prompt+from+Telegram;%F0%9F%A7%A0+Enhanced+by+Groq+LLM;%F0%9F%8E%A8+Generated+by+Pollinations+AI;%E2%9C%85+Approved+by+a+human;%F0%9F%9A%80+Published+via+Meta+Graph+API">
</picture>

![Python](https://img.shields.io/badge/Python-3.11+-06B6D4?style=for-the-badge&logo=python&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-Bot_API-2563EB?style=for-the-badge&logo=telegram&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM-8B5CF6?style=for-the-badge)
![Pollinations](https://img.shields.io/badge/Pollinations-Flux-22C55E?style=for-the-badge)
![Cloudinary](https://img.shields.io/badge/Cloudinary-Hosting-3448C5?style=for-the-badge&logo=cloudinary&logoColor=white)
![Instagram](https://img.shields.io/badge/Instagram-Graph_API-F97316?style=for-the-badge&logo=instagram&logoColor=white)

**One chat message in. One human-approved Instagram post out.**

</div>

An AI-powered Instagram content automation system that transforms user prompts into AI-generated images, enables human approval through Telegram, and integrates automated Instagram publishing using the Meta Graph API.

---

## ✨ Features

| | | |
|:---:|:---:|:---:|
| 📱 Telegram-based user interaction | 🧠 Intelligent prompt enhancement using Groq LLM | 🎨 AI image generation using Pollinations AI |
| ✋ Human-in-the-loop approval system | ✅ Approve and reject functionality | ☁️ Cloudinary-based image hosting |
| 📤 Instagram publishing integration | 🔐 Environment-based credential management | ♻️ Error handling and workflow recovery |
| 🧩 Modular Python architecture | | |

---

## 🏗️ System Architecture

<details>
<summary><b>📜 Simple text view</b></summary>

```text
User Prompt (Telegram)
        |
        v
Groq LLM Prompt Enhancement
        |
        v
Pollinations AI Image Generation
        |
        v
Telegram Approval System
        |
        +--- Rejected --> Request New Prompt
        |
     Approved
        |
        v
Cloudinary Image Hosting
        |
        v
Meta Graph API
        |
        v
Instagram Post
```

</details>

```mermaid
flowchart TB
    subgraph L1["👤 User Interaction Layer"]
        U(["User"]) <--> TG(["Telegram Bot"])
    end
    subgraph CORE["⚙️ Orchestrator"]
        M(["main.py"])
    end
    subgraph L2["🧠 AI Intelligence Layer"]
        G(["Groq LLM"])
    end
    subgraph L3["🎨 Image Generation Layer"]
        P(["Pollinations AI · Flux"])
    end
    subgraph L4["✋ Human Approval Layer"]
        A{"Approve or Reject"}
    end
    subgraph L5["☁️ Cloud Infrastructure Layer"]
        C(["Cloudinary"])
    end
    subgraph L6["📤 Publishing Layer"]
        MG(["Meta Graph API"]) --> IG(["Instagram"])
    end

    TG -- "text prompt" --> M
    M -- "raw prompt" --> G
    G -- "enhanced prompt" --> M
    M -- "enhanced prompt" --> P
    P -- "JPEG" --> A
    A -- "reject" --> TG
    A -- "approve" --> C
    C -- "public URL" --> MG

    classDef cyan fill:#0891b2,stroke:#67e8f9,color:#fff
    classDef purple fill:#7c3aed,stroke:#c4b5fd,color:#fff
    classDef blue fill:#2563eb,stroke:#93c5fd,color:#fff
    classDef green fill:#15803d,stroke:#86efac,color:#fff
    classDef orange fill:#c2410c,stroke:#fdba74,color:#fff
    class U,TG cyan
    class M,C blue
    class G purple
    class P,A green
    class MG,IG orange

    style L1 fill:transparent,stroke:#06b6d4,stroke-width:2px
    style CORE fill:transparent,stroke:#2563eb,stroke-width:2px
    style L2 fill:transparent,stroke:#8b5cf6,stroke-width:2px
    style L3 fill:transparent,stroke:#22c55e,stroke-width:2px
    style L4 fill:transparent,stroke:#22c55e,stroke-width:2px
    style L5 fill:transparent,stroke:#2563eb,stroke-width:2px
    style L6 fill:transparent,stroke:#f97316,stroke-width:2px
```

---

## 🔄 End-to-End Workflow

```mermaid
flowchart TD
    A(["💬 User Prompt"]) --> B(["🧠 Prompt Enhancement"])
    B --> C(["🎨 Image Generation"])
    C --> D(["📱 Telegram Preview"])
    D --> E{"Approval Decision"}
    E -- "✅ Approved" --> F(["☁️ Cloudinary Upload"])
    F --> G(["📦 Media Container Creation"])
    G --> H{"Media Status Check"}
    H -- "⏳ retry" --> H
    H -- "FINISHED" --> I(["📤 Instagram Publishing"])
    I --> J(["🎉 Success Notification"])
    E -- "❌ Rejected" --> R(["🔁 Request New Prompt"])
    R --> A
    J --> A

    H -- "ERROR · EXPIRED · timeout" --> X(["⚠️ Exception Handling"])
    B -. "API failure" .-> X
    C -. "API failure" .-> X
    F -. "API failure" .-> X
    I -. "API failure" .-> X
    X --> Y(["♻️ Recovery · wait 5s"])
    Y --> A

    classDef cyan fill:#0891b2,stroke:#67e8f9,color:#fff
    classDef purple fill:#7c3aed,stroke:#c4b5fd,color:#fff
    classDef blue fill:#2563eb,stroke:#93c5fd,color:#fff
    classDef green fill:#15803d,stroke:#86efac,color:#fff
    classDef orange fill:#c2410c,stroke:#fdba74,color:#fff
    class A,D,R cyan
    class B purple
    class C,J green
    class F,G,I blue
    class E,H,X,Y orange
```

---

## 🔌 API Sequence

```mermaid
sequenceDiagram
    autonumber
    actor U as 👤 User
    participant T as Telegram Bot
    participant O as Python Orchestrator
    participant G as Groq API
    participant P as Pollinations API
    participant C as Cloudinary API
    participant M as Meta Graph API
    participant I as Instagram

    rect rgba(6, 182, 212, 0.12)
        O->>T: sendMessage (ask for prompt)
        U->>T: Text prompt
        O->>T: getUpdates (long poll)
        T-->>O: Prompt
    end
    rect rgba(139, 92, 246, 0.12)
        O->>G: chat.completions.create
        G-->>O: Enhanced prompt
        O->>P: GET /image/{prompt}
        P-->>O: Image bytes
    end
    rect rgba(34, 197, 94, 0.12)
        O->>T: sendPhoto + inline buttons
        T-->>O: message_id
        T->>U: Preview
        U->>T: ✅ Approve / ❌ Reject
        O->>T: getUpdates
        T-->>O: callback_query
        O->>T: answerCallbackQuery
        O->>T: editMessageReplyMarkup
    end
    alt ✅ Approved
        O->>C: upload(generated_image.jpg)
        C-->>O: secure_url
        O->>M: POST /{user_id}/media
        M-->>O: creation_id
        loop Until FINISHED (max 20)
            O->>M: GET /{creation_id}?fields=status_code
            M-->>O: status_code
        end
        O->>M: POST /{user_id}/media_publish
        M->>I: Publish post
        M-->>O: post_id
        O->>T: Success + post_id
        T->>U: Confirmation
    else ❌ Rejected
        O->>T: "Post rejected. Try again."
        T->>U: Request new prompt
    end
```

---

## 🧩 Component Dependencies

```mermaid
flowchart LR
    ENV[(".env")]
    MAIN(["main.py"])

    MAIN --> TB(["telegram_bot.py"])
    MAIN --> GG(["groq_generator.py"])
    MAIN --> IMG(["image_generator.py"])
    MAIN --> UP(["image_uploader.py"])
    MAIN --> PUB(["instagram_publisher.py"])

    TB <--> TAPI[/"Telegram Bot API"/]
    GG <--> GAPI[/"Groq API"/]
    IMG <--> PAPI[/"Pollinations API"/]
    UP <--> CAPI[/"Cloudinary API"/]
    PUB <--> MAPI[/"Meta Graph API"/]

    ENV -.-> TB
    ENV -.-> GG
    ENV -.-> IMG
    ENV -.-> UP
    ENV -.-> PUB

    classDef cyan fill:#0891b2,stroke:#67e8f9,color:#fff
    classDef purple fill:#7c3aed,stroke:#c4b5fd,color:#fff
    classDef blue fill:#2563eb,stroke:#93c5fd,color:#fff
    classDef green fill:#15803d,stroke:#86efac,color:#fff
    classDef orange fill:#c2410c,stroke:#fdba74,color:#fff
    class MAIN blue
    class TB,TAPI cyan
    class GG,GAPI purple
    class IMG,PAPI,UP,CAPI green
    class PUB,MAPI orange
    class ENV orange
```

---

## 🛠️ Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,git,github,vscode&theme=dark" alt="Python, Git, GitHub, VS Code">

<br><br>

| 🐍 Programming | 🧠 Artificial Intelligence | 🎨 Image Generation |
|:---:|:---:|:---:|
| <img src="https://cdn.simpleicons.org/python/06B6D4" width="42" alt="Python"><br>![Python](https://img.shields.io/badge/Python-06B6D4?style=flat-square)<br>![Requests](https://img.shields.io/badge/Requests-2563EB?style=flat-square) | <h3>⚡</h3>![Groq](https://img.shields.io/badge/Groq_SDK-8B5CF6?style=flat-square)<br>![LLM](https://img.shields.io/badge/Prompt_Enhancement-7C3AED?style=flat-square) | <h3>🖼️</h3>![Pollinations](https://img.shields.io/badge/Pollinations_AI-22C55E?style=flat-square)<br>![Flux](https://img.shields.io/badge/Flux-15803D?style=flat-square) |
| **☁️ Cloud Infrastructure** | **📱 Social Media APIs** | **🤖 Automation** |
| <img src="https://cdn.simpleicons.org/cloudinary/3448C5" width="42" alt="Cloudinary"><br>![Cloudinary](https://img.shields.io/badge/Cloudinary-3448C5?style=flat-square) | <img src="https://cdn.simpleicons.org/telegram/26A5E4" width="42" alt="Telegram"> <img src="https://cdn.simpleicons.org/instagram/E4405F" width="42" alt="Instagram"> <img src="https://cdn.simpleicons.org/meta/0467DF" width="42" alt="Meta"><br>![APIs](https://img.shields.io/badge/Bot_API_·_Graph_API-F97316?style=flat-square) | <h3>🔁</h3>![Polling](https://img.shields.io/badge/Long_Polling-06B6D4?style=flat-square)<br>![Dotenv](https://img.shields.io/badge/python--dotenv-22C55E?style=flat-square) |

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Groq | LLM prompt enhancement |
| Pollinations AI | Image generation |
| Telegram Bot API | User interaction and approval |
| Cloudinary | Cloud image hosting |
| Meta Graph API | Instagram publishing |
| Requests | REST API integration |
| Python-dotenv | Environment management |

</div>

---

## 🚦 State Machine

```mermaid
stateDiagram-v2
    direction TB
    state "Waiting for Prompt" as Prompt
    state "Waiting for Approval" as Approval
    state "API Failure" as Failed
    state "Recovery" as Recovery

    [*] --> Idle
    Idle --> Prompt: start main.py
    Prompt --> Enhancing: text received
    Enhancing --> Generating
    Generating --> Approval: preview sent
    Approval --> Uploading: approve
    Approval --> Rejected: reject
    Rejected --> Prompt: new prompt
    Uploading --> Publishing
    Publishing --> Completed
    Completed --> Prompt: next post

    Enhancing --> Failed
    Generating --> Failed
    Uploading --> Failed
    Publishing --> Failed
    Failed --> Recovery: log traceback
    Recovery --> Prompt: after 5s

    classDef ok fill:#15803d,color:#fff,stroke:#86efac
    classDef bad fill:#c2410c,color:#fff,stroke:#fdba74
    classDef wait fill:#0891b2,color:#fff,stroke:#67e8f9
    classDef work fill:#7c3aed,color:#fff,stroke:#c4b5fd
    class Completed ok
    class Rejected,Failed,Recovery bad
    class Idle,Prompt,Approval wait
    class Enhancing,Generating,Uploading,Publishing work
```

---

## 🌊 Data Flow

```mermaid
flowchart TB
    subgraph TGB["📱 Telegram boundary"]
        A["💬 Raw Text<br/><code>str</code>"]
    end
    subgraph GRB["🧠 Groq boundary"]
        B["✨ Enhanced Prompt<br/><code>str</code>"]
    end
    subgraph POB["🎨 Pollinations boundary"]
        C["🖼️ Generated Image<br/><code>768×768 · .jpg</code>"]
    end
    subgraph HUB["✋ Human boundary"]
        D["✅ Approved Image<br/><code>local file</code>"]
    end
    subgraph CLB["☁️ Cloudinary boundary"]
        E["🔗 Public URL<br/><code>HTTPS string</code>"]
    end
    subgraph MEB["📤 Meta boundary"]
        F["📦 Media Container ID<br/><code>string · JSON</code>"] --> G["🆔 Instagram Post ID<br/><code>string · JSON</code>"]
    end

    A --> B --> C --> D --> E --> F
    A -. "used as caption" .-> F

    classDef cyan fill:#0891b2,stroke:#67e8f9,color:#fff
    classDef purple fill:#7c3aed,stroke:#c4b5fd,color:#fff
    classDef blue fill:#2563eb,stroke:#93c5fd,color:#fff
    classDef green fill:#15803d,stroke:#86efac,color:#fff
    classDef orange fill:#c2410c,stroke:#fdba74,color:#fff
    class A cyan
    class B purple
    class C,D green
    class E blue
    class F,G orange

    style TGB fill:transparent,stroke:#06b6d4
    style GRB fill:transparent,stroke:#8b5cf6
    style POB fill:transparent,stroke:#22c55e
    style HUB fill:transparent,stroke:#22c55e
    style CLB fill:transparent,stroke:#2563eb
    style MEB fill:transparent,stroke:#f97316
```

---

## 📂 Project Structure

```text
📦 ai-instagram-content-automation
├── 🎯 main.py                  → Orchestrates the pipeline
├── 📱 telegram_bot.py          → Prompt, preview, approval
├── 🧠 groq_generator.py        → Prompt enhancement
├── 🎨 image_generator.py       → Image generation
├── ☁️ image_uploader.py        → Public image hosting
├── 📤 instagram_publisher.py   → Container → status → publish
├── 🧪 test_instagram.py        → Instagram auth check
├── 📋 requirements.txt         → Dependencies
├── ⚙️ pyproject.toml           → Project metadata
├── 🐍 .python-version          → Python 3.11
├── 🖼️ generated_image.jpg      → Latest output
├── 🔑 .env.example             → Credential template
├── 🚫 .gitignore               → Ignored files
├── 📖 README.md                → Documentation
└── 🔐 .env                     → Secrets (local, git-ignored)
```

---

## ⚙️ Installation

```bash
git clone https://github.com/techakash32/AI-Instagram-Content-Automation.git

cd AI-Instagram-Content-Automation

python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🔐 Environment Configuration

Create a `.env` file using `.env.example` and configure your API credentials.

## ▶️ Usage

```bash
python -u main.py
```

Send an image prompt to the Telegram bot, review the generated image, and approve or reject the proposed Instagram post.

---

## 🗺️ Roadmap

```mermaid
flowchart TB
    subgraph N["🔮 Planned"]
        direction TB
        N1(["AI captions and hashtags"])
        N2(["Daily scheduling"])
        N3(["Multiple account support"])
        N4(["AI reel and video generation"])
        N5(["Docker deployment"])
        N6(["Analytics and performance tracking"])
        N7(["Database integration"])
        N8(["Web-based admin dashboard"])
    end
    subgraph T["🧪 Integration Testing"]
        direction TB
        T1(["Cloudinary hosting"])
        T2(["Instagram publishing"])
    end
    subgraph V["✅ Verified"]
        direction TB
        V1(["Telegram integration"])
        V2(["Groq prompt enhancement"])
        V3(["AI image generation"])
        V4(["Human approval"])
        V5(["Instagram authentication"])
    end

    V1 ~~~ V2 ~~~ V3 ~~~ V4 ~~~ V5
    T1 ~~~ T2
    N1 ~~~ N2 ~~~ N3 ~~~ N4 ~~~ N5 ~~~ N6 ~~~ N7 ~~~ N8

    classDef done fill:#15803d,stroke:#86efac,color:#fff
    classDef test fill:#c2410c,stroke:#fdba74,color:#fff
    classDef plan fill:#7c3aed,stroke:#c4b5fd,color:#fff
    class V1,V2,V3,V4,V5 done
    class T1,T2 test
    class N1,N2,N3,N4,N5,N6,N7,N8 plan

    style V fill:transparent,stroke:#22c55e,stroke-width:2px
    style T fill:transparent,stroke:#f97316,stroke-width:2px
    style N fill:transparent,stroke:#8b5cf6,stroke-width:2px
```

---

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">

### 👨‍💻 Akash Nagar

**AI/ML & Agentic AI Developer**

[![GitHub](https://img.shields.io/badge/GitHub-techakash32-8B5CF6?style=for-the-badge&logo=github&logoColor=white)](https://github.com/techakash32)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:06b6d4,35:2563eb,70:6d28d9,100:0f172a&height=120&section=footer">
  <img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:f97316,35:8b5cf6,70:2563eb,100:06b6d4&height=120&section=footer">
</picture>

</div>
