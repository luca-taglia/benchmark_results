def to_data_url(image_str: str) -> str:
    if not isinstance(image_str, str):
        return image_str
    if image_str.startswith('data:'):
        return image_str
    if image_str.startswith('http://') or image_str.startswith('https://'):
        return image_str
    if image_str.startswith('data:image/svg+xml;base64,'):
        return 'data:image/png;base64,' + image_str[len('data:image/svg+xml;base64,'): ]
    if image_str.startswith('data:image/svg+xml;'):
        return 'data:image/png;base64,' + image_str[len('data:image/svg+xml;'): ]
    if image_str.startswith('data:;base64,'):
        return 'data:image/png;base64,' + image_str[len('data:;base64,'): ]
    if image_str.startswith('data:;'):
        return 'data:image/png;base64,' + image_str[len('data:;'): ]
    if image_str.startswith('base64,'):
        return 'data:image/png;base64,' + image_str
    if image_str.startswith('data:'):
        return image_str
    if image_str.startswith('http://') or image_str.startswith('https://'):
        return image_str
    if image_str.startswith('data:image/svg+xml;base64,'):
        return 'data:image/png;base64,' + image_str[len('data:image/svg+xml;base64,'): ]
    if image_str.startswith('data:image/svg+xml;'):
        return 'data:image/png;base64,' + image_str[len('data:image/svg+xml;'): ]
    if image_str.startswith('data:;base64,'):
        return 'data:image/png;base64,' + image_str[len('data:;base64,'): ]
    if image_str.startswith('data:;'):
        return 'data:image/png;base64,' + image_str[len('data:;'): ]
    if image_str.startswith('base64,'):
        return 'data:image/png;base64,' + image_str
    else:
        return 'data:image/png;base64,' + image_str