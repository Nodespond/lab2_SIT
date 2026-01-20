from jinja2 import Environment

def environment(**options):
    env = Environment(**options)
    env.globals.update({
        'static': lambda path: f'/static/{path}',
    })
    return env