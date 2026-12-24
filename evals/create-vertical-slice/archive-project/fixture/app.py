def active(projects):
    return [p for p in projects if not p["archived"]]


def rename(project, actor, name):
    if project["owner"] != actor:
        raise PermissionError
    project["name"] = name


ACTIONS = {"rename": rename}


def dispatch(action, projects, key, actor, **args):
    return ACTIONS[action](projects[key], actor, **args)
