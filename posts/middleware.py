class M1:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print("M1 before view")
        response = self.get_response(request)
        print("M1 after view")
        return response
class M2:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print("M2 before view")
        response = self.get_response(request)
        print("M2 after view")
        return response