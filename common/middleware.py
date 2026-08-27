import logging
import time

logger = logging.getLogger("supporthub")


class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    def __call__(self, request):
        start_time = time.perf_counter()
        response = self.get_response(request)
        end_time = time.perf_counter()
        response_time = end_time - start_time
        user_id=getattr(
            request.user,
            'id',
            None
        )
        forwarded_for=request.META.get('HTTP_X_FORWARDED_FOR')
        if forwarded_for:
            ip=forwarded_for.split(',')[0].strip()
        else:
            ip=request.META.get('REMOTE_ADDR',"unknown")
        response["X-Forwarded-For"]=(
            f"{response_time:4f}s"
        )
        logger.info(
            "User ID=%s | Method=%s | URL=%s |" 
            " IP=%s | Status=%s | Time=%.4fs" ,
            user_id,
            request.method,
            request.get_full_path(),
            ip,
            response.status_code,
            response_time
        )
        return response