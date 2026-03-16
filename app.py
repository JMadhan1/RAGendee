import gradio as gr
import os
from ingest import ingest_document
from retriever import Retriever
from generator import generate_answer
import time

# Initialize retriever once (lazy — created on first query)
_retriever = None

def get_retriever():
    global _retriever
    if _retriever is None:
        _retriever = Retriever()
    return _retriever

def handle_ingest(file):
    if file is None:
        return "⚠️ Please upload a .txt or .pdf file first."

    file_path = file if isinstance(file, str) else file.name
    filename = os.path.basename(file_path)

    yield f"⏳ Processing **{filename}**..."
    try:
        ingest_document(file_path)
        yield f"✅ Successfully ingested **{filename}** into Endee!"
    except Exception as e:
        yield f"❌ Ingestion failed: {str(e)}"

def handle_query(query):
    if not query or len(query.strip()) == 0:
        return "⚠️ Please enter a question.", ""

    start_time = time.time()
    try:
        retriever = get_retriever()
        context_chunks = retriever.retrieve(query)
        if not context_chunks:
            return "🔍 No relevant information found. Try ingesting some documents first.", ""

        answer = generate_answer(query, context_chunks)

        sources_list = []
        seen = set()
        for c in context_chunks:
            info = f"📄 {c['source']}  —  similarity: {c['score']:.4f}"
            if info not in seen:
                sources_list.append(info)
                seen.add(info)

        sources_str = "\n".join(sources_list)
        elapsed = time.time() - start_time
        footer = f"\n\n---\n⚡ *Generated in {elapsed:.2f}s using Endee + Groq Llama 3*"

        return answer + footer, sources_str

    except Exception as e:
        return f"❌ Error: {str(e)}", ""

# ─────────────────────────────────────────
# Premium Light Theme CSS (Attractive & Modern)
# ─────────────────────────────────────────
custom_css = """
/* ── Root / Body ── */
body, .gradio-container {
    background: #f8fafc !important;
    color: #1e293b !important;
}
.gradio-container {
    max-width: 1000px !important;
    margin: 0 auto !important;
    padding: 40px 20px !important;
}
footer { display: none !important; }

/* ── Hero Header ── */
#hero-title {
    text-align: center;
    margin-bottom: 40px;
    animation: fadeInDown 0.8s ease-out;
}
#hero-title h1 {
    font-size: 3rem !important;
    font-weight: 900 !important;
    background: linear-gradient(135deg, #059669 0%, #2563eb 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -1px;
    margin-bottom: 8px !important;
}
#hero-title p {
    color: #64748b !important;
    font-size: 1.25rem;
    font-weight: 500;
}
@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-20px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ── Tabs ── */
.tab-nav {
    border-bottom: 2px solid #e2e8f0 !important;
    margin-bottom: 30px !important;
    display: flex !important;
    justify-content: center !important;
    gap: 20px !important;
}
.tab-nav button {
    background: transparent !important;
    border: none !important;
    border-bottom: 4px solid transparent !important;
    color: #64748b !important;
    font-weight: 700 !important;
    font-size: 1.1rem !important;
    padding: 12px 24px !important;
    border-top-left-radius: 12px !important;
    border-top-right-radius: 12px !important;
    transition: all 0.3s ease !important;
    margin-bottom: -2px !important;
}
.tab-nav button:hover {
    color: #2563eb !important;
    background: #eff6ff !important;
}
.tab-nav button.selected {
    color: #2563eb !important;
    border-bottom-color: #2563eb !important;
    background: #eff6ff !important;
}

/* ── Panels ── */
.tabitem {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 24px !important;
    padding: 32px !important;
    box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.05), 0 8px 10px -6px rgba(0, 0, 0, 0.05) !important;
    animation: fadeInUp 0.5s ease-out;
}
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(15px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ── Form Elements ── */
.block {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}
textarea, input[type="text"] {
    background: #f1f5f9 !important;
    border: 2px solid #e2e8f0 !important;
    border-radius: 16px !important;
    padding: 16px !important;
    color: #1e293b !important;
    font-size: 1rem !important;
    transition: all 0.2s ease !important;
}
textarea:focus, input[type="text"]:focus {
    border-color: #3b82f6 !important;
    background: #ffffff !important;
    box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.1) !important;
}

/* ── Labels ── */
.label-wrap span, label {
    font-weight: 700 !important;
    color: #475569 !important;
    font-size: 0.9rem !important;
    margin-bottom: 8px !important;
}

/* ── Primary Button ── */
.primary {
    background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
    border: none !important;
    border-radius: 16px !important;
    color: #ffffff !important;
    font-weight: 800 !important;
    font-size: 1.1rem !important;
    padding: 16px !important;
    box-shadow: 0 10px 15px -3px rgba(16, 185, 129, 0.3) !important;
    transition: all 0.3s ease !important;
    cursor: pointer;
}
.primary:hover {
    transform: translateY(-2px) rotate(-0.5deg) scale(1.02);
    box-shadow: 0 20px 25px -5px rgba(16, 185, 129, 0.4) !important;
    filter: brightness(1.1);
}
.primary:active {
    transform: translateY(1px);
}

/* ── File Upload ── */
.file-preview {
    background: #f8fafc !important;
    border: 2px dashed #cbd5e1 !important;
    border-radius: 20px !important;
}

/* ── Output Areas ── */
.markdown-text {
    background: #ffffff !important;
    border: 2px solid #f1f5f9 !important;
    border-radius: 16px !important;
    padding: 24px !important;
}
.prose {
    font-size: 1.1rem !important;
    line-height: 1.8 !important;
}

/* ── Custom Decorations ── */
.info-box {
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    border-radius: 16px;
    padding: 20px;
    margin-top: 24px;
}
.info-box ul {
    list-style: none;
    padding: 0;
    margin: 0;
}
.info-box li {
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    color: #065f46;
    font-weight: 500;
}
.info-box li:before {
    content: "✅";
    margin-right: 12px;
}
"""

# ─────────────────────────────────────────
# Build the Gradio App
# ─────────────────────────────────────────
with gr.Blocks(css=custom_css, title="Endee RAG System") as demo:
    
    # Inject Fonts via HTML (avoiding CSS @import error)
    gr.HTML("""
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        * { font-family: 'Plus Jakarta Sans', sans-serif !important; }
        code, pre, .prose code { font-family: 'JetBrains Mono', monospace !important; }
    </style>
    """)

    # Hero Section
    gr.HTML("""
    <div id="hero-title">
        <h1>Endee RAG</h1>
        <p>Experience the future of document intelligence</p>
    </div>
    """)

    with gr.Tabs():
        # ── Tab 1: Ingest ──
        with gr.TabItem("🚀 Ingest Documents"):
            with gr.Row():
                with gr.Column(scale=3):
                    gr.Markdown("### 📥 Document Upload")
                    file_input = gr.File(
                        label="Drop your PDF or TXT file here",
                        file_types=[".txt", ".pdf"],
                        type="filepath",
                    )
                    ingest_btn = gr.Button("Analyze & Index Document", variant="primary")
                    
                with gr.Column(scale=2):
                    gr.Markdown("### 📊 System Status")
                    ingest_output = gr.Markdown("*System ready for ingestion*")
                    
                    gr.HTML("""
                    <div class="info-box">
                        <ul>
                            <li><b>Ultra-fast</b> vector retrieval via Endee</li>
                            <li><b>Accurate</b> 384-D embeddings</li>
                            <li><b>Secure</b> on-prem storage</li>
                            <li><b>Smart</b> Llama 3 reasoning</li>
                        </ul>
                    </div>
                    """)

            ingest_btn.click(handle_ingest, inputs=[file_input], outputs=[ingest_output])

        # ── Tab 2: Ask ──
        with gr.TabItem("💡 Ask Anything"):
            with gr.Row():
                with gr.Column(scale=1):
                    gr.Markdown("### ❓ Your Question")
                    query_input = gr.Textbox(
                        label="",
                        placeholder="Ask a question about your documents...",
                        lines=4,
                    )
                    ask_btn = gr.Button("Query Intelligence", variant="primary")
                
                with gr.Column(scale=2):
                    gr.Markdown("### 🤖 AI Response")
                    answer_output = gr.Markdown("*Waiting for your question...*")
                    
                    with gr.Accordion("🔍 Viewed Sources", open=False):
                        sources_output = gr.Textbox(
                            label="",
                            interactive=False,
                            lines=10,
                        )

            ask_btn.click(
                handle_query,
                inputs=[query_input],
                outputs=[answer_output, sources_output],
            )

    # Footer
    gr.HTML("""
    <div style="text-align: center; margin-top: 60px; padding: 20px; border-top: 1px solid #e2e8f0; color: #94a3b8; font-size: 0.9rem;">
        Powered by <b>Endee Vector Database</b> &middot; Groq &middot; Sentence Transformers
    </div>
    """)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, share=False)
