import json
import logging
from pywebpush import webpush, WebPushException
from app.config import settings

logger = logging.getLogger(__name__)

def send_push_notification(subscription: dict, title: str, body: str, data: dict | None = None) -> bool:
    if not settings.VAPID_PRIVATE_KEY or not settings.VAPID_PUBLIC_KEY:
        logger.warning("VAPID keys tidak dikonfigurasi / VAPID keys not configured")
        return False
    payload = json.dumps({"title": title, "body": body, "data": data or {}})
    try:
        webpush(subscription_info=subscription, data=payload, vapid_private_key=settings.VAPID_PRIVATE_KEY, vapid_claims={"sub": settings.VAPID_EMAIL})
        return True
    except WebPushException as e:
        if e.response and e.response.status_code == 410:
            logger.info("Push subscription tamat / expired")
        else:
            logger.error(f"Web Push gagal: {e}")
        return False
    except Exception as e:
        logger.error(f"Push notification error: {e}")
        return False

def send_push_to_many(subscriptions: list[dict], title: str, body: str, data: dict | None = None) -> dict:
    sent, failed = 0, 0
    for sub in subscriptions:
        if send_push_notification(sub, title, body, data):
            sent += 1
        else:
            failed += 1
    return {"sent": sent, "failed": failed}