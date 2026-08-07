# To specifie all type of error 


from django.http import JsonResponse


def handler404(request, exception):
    message = "Page not found"
    response = JsonResponse(data = {'error': message})
    response.status_code = 404
    return response


def handler500(request):
    message = "Internal server Error"
    response = JsonResponse(data = {'error': message})
    response.status_code = 500
    return response