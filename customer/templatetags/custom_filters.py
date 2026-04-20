from django import template

register = template.Library()

@register.filter
def star_full(rating, index):
    """
    Checks if the star at the given index should be a full star.
    :param rating: The rating value (float).
    :param index: The current star index (1-based).
    :return: True if the star is full, else False.
    """
    return rating >= index

@register.filter
def star_half(rating, index):
    """
    Checks if the star at the given index should be a half star.
    :param rating: The rating value (float).
    :param index: The current star index (1-based).
    :return: True if the star is half, else False.
    """
    return (index - 1) < rating < index



@register.filter
def to(value, max_value):
    """This will return a list with filled stars and empty stars."""
    try:
        value = int(value) 
    except (ValueError, TypeError):
        value = 0
    
    filled_stars = '★' * value
    empty_stars = '☆' * (max_value - value)
    return filled_stars + empty_stars
