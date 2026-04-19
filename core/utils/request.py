def get_request_dict(request) -> dict:
    """
    Функция собирает все параметры из URL в словарь,
    а если один параметр встречается несколько раз - складывает все его значения в список.
    Возвращает словарь
    """
    result_dict = {}
    for param in request.query_params._list:
        if not param[1]:
            continue
        if param[0] not in result_dict:
            result_dict.update(
                {
                    param[0]: param[1]
                }
            )
        else:
            param_from_dict = result_dict[param[0]]
            lst = param_from_dict if isinstance(param_from_dict, list) else [param_from_dict]
            lst.append(param[1])
            result_dict.update(
                {
                    param[0]: lst
                }
            )
    return result_dict
