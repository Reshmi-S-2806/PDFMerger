import PyPDF2

pdfs = [
    r"C:\Users\Reshmi S\Desktop\PythonGame\file1.pdf",
    r"C:\Users\Reshmi S\Desktop\PythonGame\file2.pdf",
    r"C:\Users\Reshmi S\Desktop\PythonGame\file3.pdf"
]

merger = PyPDF2.PdfMerger()

for pdf in pdfs:
    merger.append(pdf)

merger.write(r"C:\Users\Reshmi S\Desktop\PythonGame\merged.pdf")
merger.close()

print("Merging complete merged.pdf created")
