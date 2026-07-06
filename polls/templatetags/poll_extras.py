from django.template.library import Library

register=Library()


@register.filter()
def three_digital_currency(value:int):
    return 'تومان{:,}'.format(value)


@register.filter()
def check_is_active(value):
    return value.filter(is_active=True,in_future=False).count()


@register.simple_tag(takes_context=True)
def active_url(context,*args):
    current=context.get('request').resolver_match.url_name
    if current in args:
        return 'active'