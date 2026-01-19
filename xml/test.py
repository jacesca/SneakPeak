context = {
    'ds': 'ds'
}


def xml_to_json(ele):
    return ele


row = {
    'api_response': 'api_response'
}
rows = [row]

data = ' \n'.join([
    f"VALUES ('{str(context.get('ds'))}', JSON '{xml_to_json(row["api_response"])}')"   # noqa
    for row in rows
])

print(data)
