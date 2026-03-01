from django import template
import re

register = template.Library()

BAD_WORDS = ['редиска', 'дурак', 'хам', 'идиот']


@register.filter
def censor(value):
    if not isinstance(value, str):
        raise TypeError(f"Фильтр censor требует строку. Получено: {type(value)}")

    result = value
    for word in BAD_WORDS:
        pattern = re.compile(re.escape(word), re.IGNORECASE)
        result = pattern.sub(
            lambda match: match.group()[0] + '*' * (len(match.group()) - 1),
            result
        )
    return result
