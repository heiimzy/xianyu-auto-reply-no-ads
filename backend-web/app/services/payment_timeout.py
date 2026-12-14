"""支付订单时效判断，供充值、自助解封等流程统一复用。"""
from __future__ import annotations

from datetime import timedelta

from common.models.recharge_order import RechargeOrder
from common.utils.time_utils import get_beijing_now_naive

PAYMENT_TIMEOUT = timedelta(minutes=30)


def payment_expired(order: RechargeOrder) -> bool:
    """按支付宝预下单的30分钟时限判断待付款二维码是否失效。"""
    return bool(order.created_at and order.created_at + PAYMENT_TIMEOUT <= get_beijing_now_naive())
