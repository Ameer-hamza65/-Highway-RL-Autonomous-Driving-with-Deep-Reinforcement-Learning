from markdown_pdf import Section, MarkdownPdf

def generate_pdf():
    try:
        pdf = MarkdownPdf(toc_level=2)
        with open("README.md", "r", encoding="utf-8") as f:
            content = f.read()
            
        # Clean up some markdown features that might not render well in simple PDF converters
        # like the center tags or emoji if needed, but markdown_pdf usually handles basic stuff.
        content = content.replace("<div align=\"center\">", "")
        content = content.replace("</div>", "")
        
        pdf.add_section(Section(content, toc=False))
        pdf.save("Project_Report.pdf")
        print("Successfully generated Project_Report.pdf")
    except Exception as e:
        print(f"Error generating PDF: {e}")

if __name__ == "__main__":
    generate_pdf()
