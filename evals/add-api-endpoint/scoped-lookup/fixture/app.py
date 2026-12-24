def lookup(tenant, key):
    return {("a", "1"): {"id": "1", "title": "Map", "internal": 7}}.get((tenant, key))


def summary(session, key):
    row = lookup(session["tenant"], key)
    return (200, {"title": row["title"]}) if row else (404, {"error": "missing"})


ROUTES = {("GET", "summaries"): summary}


def request(method, path, session):
    resource, key = path.strip("/").split("/")
    return ROUTES[method, resource](session, key)
