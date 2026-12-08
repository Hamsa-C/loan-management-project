
import logging

from django.db import connection
from django.http import JsonResponse
from django.views.decorators.http import require_GET

logger = logging.getLogger(__name__)


@require_GET
def database_health(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()

        if result and result[0] == 1:
            logger.info("Database health check successful")

            return JsonResponse({
                "database": "Connected",
                "status": "Healthy"
            })

    except Exception:
        logger.exception("Database health check failed")

        return JsonResponse({
            "database": "Disconnected",
            "status": "Unhealthy"
        }, status=503)

    logger.error("Database health check returned an unexpected result")

    return JsonResponse({
        "database": "Unknown",
        "status": "Unhealthy"
    }, status=503)
