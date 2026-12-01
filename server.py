from http.server import HTTPServer, BaseHTTPRequestHandler

content = '''
<html>
<head>
    <title>Vehicle Service Bill</title>
</head>
<body>
    <h2 align="center">Vehicle Service Bill</h2>

    <p>
        <b>Name:</b> JEEVAN IRUDHAYAM L<br>
        <b>Reg No:</b> 212225103001
    </p>

    <table border="1" cellpadding="10" cellspacing="0" align="center">
        <tr>
            <th>Name</th>
            <th>Vehicle Number</th>
            <th>Bill No</th>
            <th>Date</th>
            <th>Approx Price</th>
        </tr>
        <tr>
            <td>Customer Name</td>
            <td>TN 46 JI 2519</td>
            <td>101</td>
            <td>23-11-2026</td>
            <td>Rs. 2500</td>
        </tr>
    </table>
</body>
</html>
'''

class Myserver(BaseHTTPRequestHandler):
    def do_GET(self):
        print("Get request received...")
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(content.encode())

print("This is my server")

server_address = ('', 8000)
httpd = HTTPServer(server_address, Myserver)
httpd.serve_forever()
