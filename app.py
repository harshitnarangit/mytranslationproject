# (paste your full code here)

import gradio as gr
from deep_translator import GoogleTranslator
import time

print("✅ Libraries loaded successfully!\n")

# ============= TRANSLATION FUNCTIONS =============

def translate_to_hindi(text):
    """Translate English to Hindi"""
    if not text or not text.strip():
        return "⚠️ Please enter some text to translate"
    
    try:
        translator = GoogleTranslator(source='en', target='hi')
        result = translator.translate(text[:5000])
        return result
    except Exception as e:
        return f"❌ Translation error: {str(e)}\nPlease try again."

def translate_to_punjabi(text):
    """Translate English to Punjabi"""
    if not text or not text.strip():
        return "⚠️ Please enter some text to translate"
    
    try:
        translator = GoogleTranslator(source='en', target='pa')
        result = translator.translate(text[:5000])
        return result
    except Exception as e:
        return f"❌ Translation error: {str(e)}\nPlease try again."

def translate_both(text):
    """Translate to both languages"""
    if not text or not text.strip():
        return "⚠️ Please enter text", "⚠️ Please enter text"
    
    # Translate to Hindi
    hindi = translate_to_hindi(text)
    
    # Small delay to avoid rate limiting
    time.sleep(0.5)
    
    # Translate to Punjabi
    punjabi = translate_to_punjabi(text)
    
    return hindi, punjabi

def clear_all_fields():
    """Clear all input and output fields"""
    return "", "", ""

print("✅ Translation functions ready!\n")

# ============= CREATE INTERFACE =============

# Custom CSS for styling
custom_css = """
.main-header {
    text-align: center;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 25px;
    border-radius: 12px;
    margin-bottom: 25px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}

.section-header {
    background: #f8f9fa;
    padding: 12px;
    border-radius: 8px;
    border-left: 4px solid #667eea;
    margin: 15px 0;
}

.output-box {
    background: #f8f9ff;
    border: 2px solid #667eea;
    border-radius: 8px;
}

.example-box {
    background: #fff9e6;
    border-radius: 6px;
    padding: 10px;
}
"""

with gr.Blocks(css=custom_css, theme=gr.themes.Soft(), title="Language Translator") as demo:
    
    # Main Header
    gr.HTML("""
        <div class="main-header">
            <h1>🌐 English to Hindi/Punjabi Translator</h1>
            <p style="font-size: 16px; margin-top: 10px;">
                Fast • Accurate • Easy to Use
            </p>
        </div>
    """)
    
    with gr.Row():
        # ===== LEFT COLUMN: INPUT =====
        with gr.Column(scale=1):
            gr.Markdown('<div class="section-header"><b>📝 Enter English Text</b></div>')
            
            input_text = gr.Textbox(
                lines=12,
                placeholder="Type or paste your English text here...\n\nExample:\nHello! How are you today?\nI hope you are doing well.",
                label="",
                max_lines=20,
                show_label=False
            )
            
            # Examples section
            gr.Markdown('<div class="example-box"><b>📚 Quick Examples (Click to try):</b></div>')
            gr.Examples(
                examples=[
                    ["Hello, how are you?"],
                    ["I love learning new languages."],
                    ["Thank you very much for your help."],
                    ["The weather is beautiful today."],
                    ["Education is the key to success."],
                    ["Good morning! Have a great day ahead."],
                    ["Where is the nearest hospital?"],
                    ["I am very happy to meet you today."],
                    ["Please help me find the way to the station."],
                    ["India is a beautiful country with rich culture."]
                ],
                inputs=input_text,
                label=""
            )
        
        # ===== RIGHT COLUMN: OUTPUTS =====
        with gr.Column(scale=1):
            gr.Markdown('<div class="section-header"><b>🎯 Translation Results</b></div>')
            
            # Hindi Translation Section
            with gr.Group():
                gr.Markdown("### 🇮🇳 Hindi Translation (हिंदी)")
                hindi_output = gr.Textbox(
                    lines=6,
                    label="",
                    interactive=False,
                    placeholder="Your Hindi translation will appear here...",
                    show_label=False,
                    elem_classes="output-box"
                )
                with gr.Row():
                    hindi_btn = gr.Button(
                        "🔄 Translate to Hindi",
                        variant="primary",
                        size="lg",
                        scale=2
                    )
            
            # Spacing
            gr.Markdown("<br>")
            
            # Punjabi Translation Section
            with gr.Group():
                gr.Markdown("### 🇮🇳 Punjabi Translation (ਪੰਜਾਬੀ)")
                punjabi_output = gr.Textbox(
                    lines=6,
                    label="",
                    interactive=False,
                    placeholder="Your Punjabi translation will appear here...",
                    show_label=False,
                    elem_classes="output-box"
                )
                with gr.Row():
                    punjabi_btn = gr.Button(
                        "🔄 Translate to Punjabi",
                        variant="primary",
                        size="lg",
                        scale=2
                    )
    
    # ===== ACTION BUTTONS =====
    gr.Markdown("---")
    with gr.Row():
        both_btn = gr.Button(
            "⚡ Translate to BOTH Languages Simultaneously",
            variant="secondary",
            size="lg",
            scale=3
        )
        clear_btn = gr.Button(
            "🗑️ Clear All Fields",
            variant="stop",
            size="lg",
            scale=1
        )
    
    # ===== INFORMATION PANEL =====
    gr.Markdown("---")
    with gr.Accordion("ℹ️ Features & Instructions", open=False):
        gr.Markdown(
            """
            ### ✨ Key Features:
            
            | Feature | Description |
            |---------|-------------|
            | ⚡ **Lightning Fast** | Instant translations with no waiting |
            | 🎯 **High Accuracy** | Powered by Google Translate's neural engine |
            | 💾 **Zero Setup** | No downloads, no installations |
            | 📱 **Universal Access** | Works on any device - PC, tablet, or phone |
            | 🔒 **Reliable** | Cloud-based, never crashes |
            | 🌐 **Multi-Language** | English → Hindi & Punjabi |
            
            ### 📖 How to Use:
            
            1. **Enter Text**: Type or paste English text in the left box (up to 5000 characters)
            2. **Choose Language**: Click the button for Hindi or Punjabi translation
            3. **Both at Once**: Use "Translate to BOTH" for simultaneous translation
            4. **Try Examples**: Click any example sentence to test instantly
            5. **Clear**: Reset all fields with the Clear button
            
            ### 🛠️ Technical Details:
            
            - **Translation Engine**: Google Translate API
            - **Library**: deep-translator (Python)
            - **Character Limit**: 5,000 per translation
            - **Languages Supported**: 
              - Source: English (en)
              - Target 1: Hindi (hi) - हिंदी
              - Target 2: Punjabi (pa) - ਪੰਜਾਬੀ
            
            ### 💡 Tips for Best Results:
            
            - Use proper punctuation for better translation
            - Break very long texts into smaller paragraphs
            - Check spelling for accurate results
            - Context helps - provide complete sentences
            
            ### 🎓 Use Cases:
            
            - Learning Hindi or Punjabi
            - Translating documents
            - Communication assistance
            - Educational purposes
            - Content localization
            - Quick reference tool
            """
        )
    
    # ===== CONNECT BUTTONS TO FUNCTIONS =====
    
    hindi_btn.click(
        fn=translate_to_hindi,
        inputs=input_text,
        outputs=hindi_output
    )
    
    punjabi_btn.click(
        fn=translate_to_punjabi,
        inputs=input_text,
        outputs=punjabi_output
    )
    
    both_btn.click(
        fn=translate_both,
        inputs=input_text,
        outputs=[hindi_output, punjabi_output]
    )
    
    clear_btn.click(
        fn=clear_all_fields,
        inputs=None,
        outputs=[input_text, hindi_output, punjabi_output]
    )

print("✅ Gradio interface created successfully!\n")

# ============= LAUNCH APPLICATION =============

print("=" * 70)
print("🚀 LAUNCHING TRANSLATOR APPLICATION...")
print("=" * 70)
print("\n⏳ Starting Gradio server...\n")

# Launch with public link
demo.launch(
    share=True,          # Create shareable public link
    debug=False,         # Disable debug mode for stability
    show_error=True,     # Show errors if they occur
    server_name="0.0.0.0",
    quiet=False
)

print("\n" + "=" * 70)
print("✅ SUCCESS! YOUR TRANSLATOR IS NOW LIVE!")
print("=" * 70)

print("""
╔══════════════════════════════════════════════════════════════════╗
║                     🎉 TRANSLATOR READY! 🎉                      ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  📱 PUBLIC LINK: Click the URL above (https://xxxxx.gradio.live) ║
║                                                                  ║
║  ✨ Features:                                                    ║
║     • Instant translations                                       ║
║     • English → Hindi & Punjabi                                  ║
║     • Beautiful, user-friendly interface                         ║
║     • Works on any device                                        ║
║                                                                  ║
║  🔗 Share: Send the link to anyone - no login required          ║
║                                                                  ║
║  ⏰ Link valid for: 72 hours                                     ║
║                                                                  ║
║  💡 Pro Tip: Bookmark the link for quick access                 ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

🎯 Start translating now! Enjoy your app!
""")
