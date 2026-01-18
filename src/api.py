"""
RESTful API Endpoints
"""

class APIService:
    def __init__(self):
        self.routes = {}
    
    def register_route(self, path, handler):
        """Register API route"""
        self.routes[path] = handler
        return True
    
    def handle_request(self, path):
        """Handle API request"""
        handler = self.routes.get(path)
        return handler() if handler else "404 Not Found"
