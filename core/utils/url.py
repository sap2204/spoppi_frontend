from typing import Union
from urllib.parse import urlparse, urlencode, urlunparse, parse_qsl, unquote
from starlette.datastructures import URL


def add_params(url: Union[str, URL], params: dict, unique: bool) -> str:
    """
    Добавление параметров пути в URL

    Пример:
    url = 'https://google.com'
    params = {'client_id': 123, 'state': 12345}

    result = 'https://google.com?client_id=123&state=12345'

    :param url: URL, в который добавлять параметры
    :param params: Словарь параметров для добавления
    :param unique: Если True - переданные параметры заменятся в предыдущем запросе (dict). Если False - добавятся (tuple).
    :return: URL с параметрами
    """
    url = str(url)
    parse = urlparse(url)
    url_parts = list(parse)
    # for par in params.copy():
    #     if params.get(par) is None or params.get(par) == 'None':
    #         params.pop(par)
    query_dict = parse_qsl(parse.query)
    pars_list = [(k, v) for k, v in params.items() if (v is not None and v != '')]
    for par in pars_list:
        if unique:
            for x in query_dict:
                if x[0] == par[0]:
                    idx = query_dict.index(x)
                    query_dict.__delitem__(idx)
        query_dict.append(par)

    url_parts[4] = urlencode(query_dict)
    # return unquote(urlunparse(url_parts))
    return urlunparse(url_parts)

