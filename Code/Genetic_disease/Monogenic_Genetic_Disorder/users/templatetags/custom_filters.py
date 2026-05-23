from django import template

register = template.Library()

@register.filter
def lookup(dictionary, key):
    """Custom filter to lookup dictionary values in templates"""
    if dictionary and key:
        return dictionary.get(key, '')
    return ''
