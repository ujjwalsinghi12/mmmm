import json
from http.server import BaseHTTPRequestHandler
import urllib.parse

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Serve the main page with instructions
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Document Converter Pro</title>
            <style>
                body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
                .container { text-align: center; }
                .converter { margin: 20px 0; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }
                button { background: #4CAF50; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
                button:hover { background: #45a049; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📄 Document Converter Pro</h1>
                <p>Convert your documents with ease using our powerful online tools</p>
                
                <div class="converter">
                    <h2>PDF OCR Converter</h2>
                    <p>Convert scanned PDFs to searchable, text-based PDFs</p>
                    <form action="/api/ocr" method="post" enctype="multipart/form-data">
                        <input type="file" name="pdf_file" accept=".pdf" required>
                        <br><br>
                        <button type="submit">Process PDF with OCR</button>
                    </form>
                </div>
                
                <div class="converter">
                    <h2>Excel to CSV Converter</h2>
                    <p>Convert Excel files to CSV format quickly and efficiently</p>
                    <form action="/api/convert" method="post" enctype="multipart/form-data">
                        <input type="file" name="excel_file" accept=".xlsx,.xls" required>
                        <br><br>
                        <button type="submit">Convert to CSV</button>
                    </form>
                </div>
                
                <p><strong>Note:</strong> This service connects to external processing services for document conversion.</p>
            </div>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

    def do_POST(self):
        if self.path == '/api/ocr':
            # Handle PDF OCR request
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            response = {
                'status': 'success',
                'message': 'PDF sent to OCR service successfully! (Demo mode)',
                'note': 'In a real implementation, this would connect to an external OCR service'
            }
            self.wfile.write(json.dumps(response).encode())
            
        elif self.path == '/api/convert':
            # Handle Excel to CSV conversion request
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            response = {
                'status': 'success',
                'message': 'Excel sent to conversion service successfully! (Demo mode)',
                'note': 'In a real implementation, this would connect to an external conversion service'
            }
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()