"""
Zalopay CS Knowledge Base QA Agent
GreenNode Claw-a-thon 2026

Architecture: FastAPI + OpenAI-compatible API (GreenNode MaaS) + Simple RAG
"""

import os
import json
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI

# Load .env file
load_dotenv()

# ============================================================
# CONFIG — Điền thông tin GreenNode MaaS của bạn vào đây
# ============================================================
GREENNODE_API_KEY = os.getenv("GREENNODE_API_KEY", "your-api-key-here")
GREENNODE_BASE_URL = os.getenv("GREENNODE_BASE_URL", "https://maas-llm-aiplatform-hcm.api.vngcloud.vn/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "qwen/qwen3-5-27b")

# ============================================================
# LOAD KNOWLEDGE BASE
# ============================================================
KB_FILE = Path(__file__).parent / "knowledge_base.md"

def load_knowledge_base() -> str:
    """Đọc toàn bộ knowledge base từ file markdown"""
    if KB_FILE.exists():
        return KB_FILE.read_text(encoding="utf-8")
    return "Knowledge base chưa được tải."

KNOWLEDGE_BASE = load_knowledge_base()

# ============================================================
# SYSTEM PROMPT
# ============================================================
SYSTEM_PROMPT_FILE = Path(__file__).parent / "system_prompt.md"

def load_system_prompt() -> str:
    if SYSTEM_PROMPT_FILE.exists():
        return SYSTEM_PROMPT_FILE.read_text(encoding="utf-8")
    return "Bạn là trợ lý CS của Zalopay."

SYSTEM_PROMPT = load_system_prompt()

# ============================================================
# OPENAI CLIENT (tương thích GreenNode MaaS)
# ============================================================
client = OpenAI(
    api_key=GREENNODE_API_KEY,
    base_url=GREENNODE_BASE_URL
)

def query_agent(user_question: str) -> dict:
    """
    Gửi câu hỏi đến agent và nhận câu trả lời.
    Agent sẽ tra cứu trong knowledge base và trả về:
    - Câu trả lời chính xác kèm nguồn
    - Draft email/chat cho nhân viên gửi khách
    """
    full_system = f"""{SYSTEM_PROMPT}

## Knowledge Base Nội Bộ Zalopay
Dưới đây là toàn bộ tài liệu knowledge base bạn được phép tham chiếu:

{KNOWLEDGE_BASE}
"""

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": full_system},
                {"role": "user", "content": f"Câu hỏi của khách: {user_question}"}
            ],
            temperature=0.3,
            max_tokens=4000
        )
        msg = response.choices[0].message
        answer = msg.content if msg.content else (getattr(msg, 'reasoning', None) or 'Không tìm thấy câu trả lời phù hợp trong knowledge base.')
        kb, email, chat = _parse_sections(answer)
        # Bỏ markdown bold (**)
        email = email.replace('**', '')
        chat = chat.replace('**', '')
        # Bỏ dòng "Tiêu đề: ..." ở đầu email
        email_lines = email.strip().split('\n')
        if email_lines and (email_lines[0].lower().startswith('tiêu đề') or email_lines[0].lower().startswith('tieu de')):
            email = '\n'.join(email_lines[1:]).strip()
        # Đảm bảo email dùng "bạn" và "Zalopay" (không dùng "em", "anh/chị")
        for wrong, right in [('Em ', 'Zalopay '), ('em ', 'Zalopay '), ('Anh/chị', 'Bạn'), ('anh/chị', 'bạn'), ('Chào anh/chị', 'Chào bạn'), ('Mong anh/chị', 'Mong bạn')]:
            email = email.replace(wrong, right)
        # Đảm bảo chat dùng "anh/chị" cho khách (không dùng "bạn") và "em" cho Zalopay (không dùng "Zalopay")
        for wrong, right in [
            ('của bạn', 'của anh/chị'),
            ('cho bạn', 'cho anh/chị'),
            ('Bạn vui lòng', 'Anh/chị vui lòng'),
            ('bạn vui lòng', 'anh/chị vui lòng'),
            ('Bạn có thể', 'Anh/chị có thể'),
            ('bạn có thể', 'anh/chị có thể'),
            ('Chào bạn', 'Dạ chào anh/chị'),
            ('với bạn', 'với anh/chị'),
            ('hỗ trợ bạn', 'hỗ trợ anh/chị'),
            ('giúp bạn', 'giúp anh/chị'),
            ('Zalopay luôn sẵn sàng', 'em luôn sẵn sàng hỗ trợ anh/chị'),
            ('Zalopay sẽ hỗ trợ', 'em sẽ hỗ trợ'),
            ('Zalopay đã kiểm tra', 'em đã kiểm tra'),
            ('Zalopay kiểm tra', 'em kiểm tra'),
        ]:
            chat = chat.replace(wrong, right)
        return {"success": True, "answer": answer, "kb": kb, "email": email, "chat": chat}
    except Exception as e:
        err = f"Lỗi kết nối API: {str(e)}"
        return {"success": False, "error": str(e), "answer": err, "kb": err, "email": "", "chat": ""}


def _parse_sections(text: str):
    """Tách response thành kb, email, chat dựa trên header"""
    parts = text.split('\n---\n')
    kb = email = chat = ''
    for part in parts:
        t = part.strip()
        if not t:
            continue
        lower = t.lower()
        lines = t.split('\n')
        body = '\n'.join(lines[1:]).strip() if lines and lines[0].startswith('###') else t
        if 'draft email' in lower or ('email' in lower and 'gui' in lower):
            email = body
        elif 'draft chat' in lower or ('chat' in lower and 'gui' in lower):
            chat = body
        elif 'knowledge base' in lower or 'ket qua' in lower or 'tra loi' in lower:
            kb = body
        elif not kb:
            kb = body
    if not kb and not email and not chat:
        kb = text
    return kb, email, chat


# ============================================================
# FASTAPI APP
# ============================================================
app = FastAPI(
    title="Zalopay CS QA Agent",
    description="CS Knowledge Base QA Agent cho ví điện tử Zalopay",
    version="1.0.0"
)

# Serve static files (mascot images, etc.)
STATIC_DIR = Path(__file__).parent / "static"
STATIC_DIR.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# ============================================================
# UI — Giao diện web đơn giản
# ============================================================
HTML_UI = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Zalopay CS Agent</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { font-family: 'Segoe UI', sans-serif; background: #050b1a; min-height: 100vh; color: white; }

        /* ===== HEADER ===== */
        .header {
            background: linear-gradient(160deg, #030918 0%, #0a1a3f 45%, #0047cc 100%);
            padding: 0 36px;
            border-bottom: 1px solid rgba(0,104,255,0.3);
            position: relative;
            overflow: hidden;
        }
        .header-grid-bg {
            position: absolute; inset: 0;
            background-image:
                linear-gradient(rgba(0,104,255,0.07) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0,104,255,0.07) 1px, transparent 1px);
            background-size: 30px 30px;
            pointer-events: none;
        }
        .header-inner {
            position: relative;
            display: flex;
            align-items: flex-end;
            justify-content: space-between;
            max-width: 900px;
            margin: 0 auto;
        }
        .header-text { padding: 28px 0 24px; }
        .brand-tag {
            display: inline-flex; align-items: center; gap: 6px;
            background: rgba(0,104,255,0.25);
            border: 1px solid rgba(0,104,255,0.5);
            border-radius: 20px; padding: 3px 12px;
            font-size: 11px; color: #7ec8ff;
            margin-bottom: 12px;
        }
        .brand-dot { width: 7px; height: 7px; background: #1d9e75; border-radius: 50%; animation: pulse 1.5s infinite; }
        @keyframes pulse { 0%,100%{opacity:1;} 50%{opacity:0.35;} }
        .header-greeting { font-size: 14px; color: rgba(255,255,255,0.75); font-weight: 400; margin-bottom: 2px; }
        .header h1 { font-size: 28px; font-weight: 700; color: #5bb8ff; line-height: 1.2; }
        .header p { font-size: 13px; color: rgba(255,255,255,0.45); margin-top: 8px; }

        .mascot-strip {
            display: flex;
            align-items: flex-end;
            flex-shrink: 0;
        }
        .mascot-strip img {
            height: 220px;
            width: auto;
            object-fit: contain;
            object-position: bottom;
            filter: drop-shadow(0 4px 20px rgba(0,80,255,0.4));
            margin-left: -40px;
        }
        .mascot-strip img:first-child { margin-left: 0; }

        /* ===== CONTAINER ===== */
        .container { max-width: 900px; margin: 28px auto; padding: 0 20px; }

        /* ===== CARD ===== */
        .card {
            background: #0d1525;
            border: 1px solid rgba(0,104,255,0.2);
            border-radius: 14px;
            padding: 22px;
            margin-bottom: 16px;
        }

        .input-label {
            font-size: 11px; font-weight: 600;
            color: #5bb8ff; letter-spacing: 0.6px;
            text-transform: uppercase; margin-bottom: 10px;
        }

        textarea {
            width: 100%;
            background: #060c1a;
            border: 1px solid rgba(0,104,255,0.3);
            border-radius: 10px;
            padding: 12px 14px;
            font-size: 14px;
            color: rgba(255,255,255,0.85);
            resize: vertical;
            min-height: 80px;
            font-family: inherit;
            transition: border-color 0.2s;
        }
        textarea::placeholder { color: rgba(255,255,255,0.28); }
        textarea:focus { outline: none; border-color: #0068ff; }

        /* Chips */
        .chips { display: flex; flex-wrap: wrap; gap: 7px; margin: 12px 0; }
        .chip {
            background: rgba(0,104,255,0.12);
            color: #7ec8ff;
            border: 1px solid rgba(0,104,255,0.25);
            font-size: 12px; padding: 5px 12px;
            border-radius: 20px; cursor: pointer;
            font-family: inherit; transition: background 0.2s;
        }
        .chip:hover { background: rgba(0,104,255,0.28); }

        /* Submit */
        .btn {
            background: linear-gradient(135deg, #0047cc, #0068ff, #00a3ff);
            color: white; border: none;
            padding: 13px 28px; border-radius: 10px;
            font-size: 15px; font-weight: 600;
            cursor: pointer; margin-top: 4px;
            width: 100%; font-family: inherit;
            transition: opacity 0.2s;
        }
        .btn:hover { opacity: 0.9; }
        .btn:disabled { opacity: 0.5; cursor: not-allowed; }

        /* Loading */
        .loading {
            display: none; text-align: center;
            padding: 24px; color: #5bb8ff; font-size: 14px;
        }
        .spinner {
            display: inline-block; width: 22px; height: 22px;
            border: 3px solid rgba(0,104,255,0.2);
            border-top-color: #0068ff;
            border-radius: 50%;
            animation: spin 0.8s linear infinite;
            margin-right: 8px; vertical-align: middle;
        }
        @keyframes spin { to { transform: rotate(360deg); } }

        /* Results */
        .result-section { display: none; }

        .result-card { margin-bottom: 14px; }

        .result-header {
            display: flex; align-items: center;
            justify-content: space-between;
            margin-bottom: 8px;
        }
        .tag {
            display: inline-flex; align-items: center; gap: 5px;
            font-size: 11px; font-weight: 600;
            padding: 4px 10px; border-radius: 20px;
        }
        .tag-kb    { background: rgba(0,104,255,0.2);  color: #5bb8ff; }
        .tag-email { background: rgba(29,158,117,0.18); color: #4de0b0; }
        .tag-chat  { background: rgba(253,126,20,0.15); color: #ffaa55; }

        .copy-btn {
            background: rgba(255,255,255,0.07);
            color: rgba(255,255,255,0.5);
            border: 1px solid rgba(255,255,255,0.1);
            font-size: 12px; padding: 4px 10px;
            border-radius: 8px; cursor: pointer;
            font-family: inherit; transition: all 0.2s;
        }
        .copy-btn:hover { background: rgba(255,255,255,0.14); color: white; }

        .result-box {
            background: #060c1a;
            border-left: 3px solid #0068ff;
            border-radius: 0 10px 10px 0;
            padding: 16px; white-space: pre-wrap;
            font-size: 14px; line-height: 1.8;
            color: rgba(255,255,255,0.85);
        }
        .result-box.email-box { border-left-color: #1d9e75; }
        .result-box.chat-box  { border-left-color: #fd7e14; }

        .footer { text-align: center; color: rgba(255,255,255,0.18); font-size: 12px; padding: 24px 0 16px; }
    </style>
</head>
<body>

<div class="header">
    <div class="header-grid-bg"></div>
    <div class="header-inner">
        <div class="header-text">
            <div class="brand-tag">
                <svg width="12" height="12" viewBox="0 0 12 12"><circle cx="6" cy="6" r="6" fill="#0068ff"/><text x="6" y="8.5" text-anchor="middle" font-size="8" fill="white" font-weight="bold" font-family="Arial">Z</text></svg>
                Zalopay · CS Agent
            </div>
            <div class="header-greeting">Xin chào! Mình là</div>
            <h1>Toro CS Assistant</h1>
            <p>Tra cứu KB &amp; soạn thảo phản hồi khách hàng</p>
        </div>
        <div class="mascot-strip">
            <img src="/static/Tofu.png" alt="Tofu">
            <img src="/static/Toro.png" alt="Toro">
            <img src="/static/Tofi.png" alt="Tofi">
        </div>
    </div>
</div>

<div class="container">
    <div class="card">
        <div class="input-label">📋 Câu hỏi / Vấn đề khách hàng</div>
        <textarea id="question" placeholder="Nhập câu hỏi hoặc mô tả vấn đề. Ví dụ: Khách bức xúc bị trừ tiền nhưng giao dịch nạp điện thoại thất bại. TransID: 26061500188..."></textarea>

        <div class="chips">
            <button class="chip" onclick="setExample(this)">Không nạp được tiền</button>
            <button class="chip" onclick="setExample(this)">Rút tiền về ngân hàng bao lâu?</button>
            <button class="chip" onclick="setExample(this)">Xác thực eKYC thất bại</button>
            <button class="chip" onclick="setExample(this)">Chuyển tiền nhầm người</button>
            <button class="chip" onclick="setExample(this)">Quên mã PIN</button>
            <button class="chip" onclick="setExample(this)">Không nhận được cashback</button>
        </div>

        <button class="btn" onclick="askAgent()" id="submitBtn">🔍 Tra cứu Knowledge Base</button>
    </div>

    <div class="loading" id="loading">
        <span class="spinner"></span>Đang tìm kiếm trong knowledge base...
    </div>

    <div class="result-section" id="result">
        <div class="card result-card">
            <div class="result-header">
                <span class="tag tag-kb">📌 Kết quả Knowledge Base</span>
                <button class="copy-btn" onclick="copyText('kbBox')">📋 Sao chép</button>
            </div>
            <div class="result-box" id="kbBox"></div>
        </div>
        <div class="card result-card">
            <div class="result-header">
                <span class="tag tag-email">✉️ Draft Email gửi khách</span>
                <button class="copy-btn" onclick="copyText('emailBox')">📋 Sao chép</button>
            </div>
            <div class="result-box email-box" id="emailBox"></div>
        </div>
        <div class="card result-card">
            <div class="result-header">
                <span class="tag tag-chat">💬 Draft Chat gửi khách</span>
                <button class="copy-btn" onclick="copyText('chatBox')">📋 Sao chép</button>
            </div>
            <div class="result-box chat-box" id="chatBox"></div>
        </div>
    </div>
</div>

<div class="footer">Zalopay CS Agent v1.0 | GreenNode Claw-a-thon 2026 | Hotline: 1900 545436</div>

<script>
function setExample(btn) {
    document.getElementById('question').value = btn.textContent;
}

function copyText(id) {
    const text = document.getElementById(id).textContent;
    navigator.clipboard.writeText(text).then(() => {
        const btn = event.target;
        btn.textContent = '✅ Đã sao chép';
        setTimeout(() => btn.textContent = '📋 Sao chép', 2000);
    });
}

async function askAgent() {
    const question = document.getElementById('question').value.trim();
    if (!question) { alert('Vui lòng nhập câu hỏi!'); return; }

    document.getElementById('submitBtn').disabled = true;
    document.getElementById('loading').style.display = 'block';
    document.getElementById('result').style.display = 'none';

    try {
        const response = await fetch('/ask', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ question })
        });
        const data = await response.json();

        document.getElementById('kbBox').textContent = data.kb || data.answer || '';
        document.getElementById('emailBox').textContent = data.email || '';
        document.getElementById('chatBox').textContent = data.chat || '';
        document.getElementById('result').style.display = 'block';
    } catch (err) {
        document.getElementById('kbBox').textContent = 'Lỗi kết nối. Vui lòng thử lại.';
        document.getElementById('emailBox').textContent = '';
        document.getElementById('chatBox').textContent = '';
        document.getElementById('result').style.display = 'block';
    }

    document.getElementById('loading').style.display = 'none';
    document.getElementById('submitBtn').disabled = false;
    document.getElementById('result').scrollIntoView({ behavior: 'smooth' });
}

document.getElementById('question').addEventListener('keydown', function(e) {
    if (e.ctrlKey && e.key === 'Enter') askAgent();
});
</script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def home():
    return HTML_UI

@app.post("/ask")
async def ask(request: Request):
    body = await request.json()
    question = body.get("question", "").strip()
    if not question:
        return JSONResponse({"success": False, "answer": "Vui lòng nhập câu hỏi."})
    result = query_agent(question)
    return JSONResponse(result)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "Zalopay CS Agent", "version": "1.0.0"}

# ============================================================
# ENTRY POINT
# ============================================================
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
