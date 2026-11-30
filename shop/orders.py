from shop import notify

TRANSITIONS = {'NEW': 'PAID', 'PAID': 'SHIPPED', 'SHIPPED': 'DELIVERED'}


def next_status(status):
    try:
        return TRANSITIONS[status]
    except KeyError:
        raise ValueError(f'no transition from {status}') from None


def checkout(order):
    notify.send_receipt(order['email'])
    return next_status(order['status'])
