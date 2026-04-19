import time
import datetime
from typing import Callable

from fastapi import Request, Response
from fastapi.routing import APIRoute


class TimedRoute(APIRoute):
    def get_route_handler(self) -> Callable:
        original_route_handler = super().get_route_handler()

        async def custom_route_handler(request: Request) -> Response:
            before = time.time()
            response: Response = await original_route_handler(request)
            duration = time.time() - before
            response.headers["X-Response-Time"] = str(duration)
            print(f'INFO: '
                  f'Time: {datetime.datetime.now().strftime("%H:%M:%S")}, '
                  f'client: {request.client.host}:{request.client.port} - '
                  f'"{request.method} {request.url}" {response.status_code}')
            return response

        return custom_route_handler
