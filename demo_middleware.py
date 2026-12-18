from django.http import HttpResponse


class CataloguePreviewMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method not in ('GET', 'HEAD', 'OPTIONS') or request.path.startswith(
            ('/admin/', '/checkout/', '/order/', '/success/', '/yourorder/', '/cart/')
        ):
            return HttpResponse(
                '<h1>Catalogue demo</h1><p>Accounts, checkout and payments are '
                'unavailable in this preview.</p><a href="/product/">Browse products</a>',
                status=403,
            )
        response = self.get_response(request)
        if 'text/html' in response.get('Content-Type', '') and not response.streaming:
            response.content = response.content.replace(
                b'<body>', b'<body><div style="background:#17324d;color:white;text-align:center;padding:10px">Catalogue demo - accounts, checkout and payments are unavailable.</div>', 1
            )
            if response.has_header('Content-Length'):
                response['Content-Length'] = len(response.content)
        return response

