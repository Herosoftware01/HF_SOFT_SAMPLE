from django import template
register = template.Library()

@register.filter
def get_key(dict_data, key):
    return dict_data.get(key, 0)