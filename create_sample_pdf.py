"""
Generate a sample PDF for testing the RAG system.
Run: python create_sample_pdf.py
Output: sample_healthcare_ai.pdf
"""

try:
    from fpdf import FPDF
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "fpdf2", "-q"])
    from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, "AI in Healthcare - Research Report 2024", align="C", new_x="LMARGIN", new_y="NEXT")
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def chapter_title(self, title):
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(0, 80, 60)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def chapter_body(self, body):
        self.set_font("Helvetica", "", 11)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 6, body)
        self.ln(4)


pdf = PDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)

# -- Page 1 --
pdf.add_page()
pdf.set_font("Helvetica", "B", 22)
pdf.set_text_color(0, 100, 80)
pdf.cell(0, 15, "Artificial Intelligence", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.cell(0, 15, "in Modern Healthcare", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.ln(6)
pdf.set_font("Helvetica", "", 12)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 8, "A Comprehensive Research Report | 2024 Edition", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.ln(20)

pdf.chapter_title("1. Introduction")
pdf.chapter_body(
    "Artificial Intelligence (AI) is revolutionizing the healthcare industry by enabling faster diagnoses, "
    "personalized treatments, and more efficient hospital operations. The global AI in healthcare market is "
    "projected to reach $187.95 billion by 2030, growing at a compound annual growth rate (CAGR) of 37%.\n\n"
    "Machine learning algorithms, natural language processing, and computer vision are the three pillars of "
    "AI adoption in healthcare. These technologies are being used across the entire spectrum of medical practice, "
    "from drug discovery to post-treatment monitoring."
)

pdf.chapter_title("2. Medical Imaging and Diagnostics")
pdf.chapter_body(
    "AI-powered imaging tools can detect diseases such as cancer, diabetic retinopathy, and cardiovascular "
    "conditions with accuracy rates exceeding 95%. Google DeepMind developed an AI system that can detect over "
    "50 eye diseases from retinal scans with the same accuracy as leading ophthalmologists.\n\n"
    "Convolutional Neural Networks (CNNs) are particularly effective in analyzing X-rays, MRIs, and CT scans. "
    "Studies have shown that AI can reduce diagnostic errors by up to 85% when used alongside human radiologists."
)

pdf.chapter_title("3. Drug Discovery")
pdf.chapter_body(
    "Traditional drug discovery takes 10-15 years and costs approximately $2.6 billion per drug. AI can reduce "
    "this timeline to 3-5 years by predicting molecular interactions, identifying potential drug candidates, and "
    "simulating clinical trials.\n\n"
    "Companies like Insilico Medicine used AI to identify a novel drug candidate for idiopathic pulmonary fibrosis "
    "in just 18 months, a process that would typically take 4-5 years."
)

# -- Page 2 --
pdf.chapter_title("4. Personalized Medicine")
pdf.chapter_body(
    "AI analyzes patient genomic data, lifestyle factors, and medical history to create personalized treatment "
    "plans. This approach has shown a 30% improvement in treatment outcomes for cancer patients compared to "
    "standard protocols.\n\n"
    "Pharmacogenomics, powered by AI, predicts how patients will respond to specific medications based on their "
    "genetic profile, reducing adverse drug reactions by up to 40%."
)

pdf.chapter_title("5. Vector Databases in Healthcare AI")
pdf.chapter_body(
    "Vector databases like Endee play a crucial role in healthcare AI by enabling efficient similarity search "
    "across medical embeddings. When medical records, research papers, or imaging data are converted into "
    "high-dimensional vectors, vector databases allow for:\n\n"
    "- Rapid retrieval of similar patient cases for diagnosis support\n"
    "- Efficient literature search across millions of medical publications\n"
    "- Real-time matching of symptoms to potential conditions\n"
    "- Accelerated drug-target interaction screening\n\n"
    "Endee's cosine similarity search with INT8 precision offers the ideal balance between search accuracy "
    "and computational efficiency for healthcare applications processing millions of records."
)

pdf.chapter_title("6. Ethical Considerations")
pdf.chapter_body(
    "Healthcare AI systems require access to sensitive patient data. HIPAA compliance and GDPR regulations "
    "mandate strict data handling procedures. Federated learning allows AI models to learn from distributed "
    "datasets without centralizing patient information.\n\n"
    "Algorithmic bias is a key concern. A 2019 study in Science found that a widely used healthcare algorithm "
    "exhibited racial bias. Ensuring diverse training datasets and regular bias audits are essential."
)

pdf.chapter_title("7. Future Outlook")
pdf.chapter_body(
    "By 2035, AI is expected to be integrated into every major healthcare workflow. Key trends include:\n\n"
    "- Autonomous surgical robots guided by real-time AI analysis\n"
    "- Predictive health monitoring through wearable devices\n"
    "- AI-driven pandemic preparedness and response systems\n"
    "- Quantum computing-enhanced drug simulations\n\n"
    "The convergence of AI, genomics, and IoT in healthcare promises to extend human life expectancy by an "
    "estimated 5-10 years over the next two decades."
)

output_path = "sample_healthcare_ai.pdf"
pdf.output(output_path)
print(f"Sample PDF created: {output_path}")
