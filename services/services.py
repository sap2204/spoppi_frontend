"""Модуль, в котором находятся предки и потомки объектов"""


import requests
from .mapping_config import TYPE_META, LIFE_CYCLE_STEP_ID


BASE_URL = "http://localhost:8001/api"


class ParentsChildrenService:
    """Класс, в котором находятся родители и потомки объектов"""

    def get_hierarchy(self, object_id: int):
        """Главный метод. Получает иерархию для переданного объекта"""
        return {
            'ПРЕДКИ': self.get_parents(object_id),
            'ПОТОМКИ': self.get_children(object_id)
        }


    def get_children(self, object_id: int):
        """Метод получения потомков. Идем ВНИЗ: proj_obj = object_id"""

        url = f"{BASE_URL}/technical_processes_compound?proj_obj={object_id}"
        response = requests.get(url)
        if response.status_code != 200:
            return []

        data = response.json().get('results', [])

        results = []

        for item in data:
            # Получение данных из таблицы связей объектов для конкретного объекта
            part_obj = item.get('part_obj')
            #proj_obj_type = item.get('proj_obj_type')
            part_obj_type = item.get('part_obj_type') # тип объекта, указывается таблица для этого объекта

            # Получение описания объекта из конкретной таблицы (например, для articles, part_blanks и т.д.)
            obj = self.__get_object_description(part_obj, part_obj_type)

            if obj:
                results.append(obj)

        return results

    def get_parents(self, object_id: int):
        """Метод получения предков. Идем ВВЕРХ: part_obj = object_id"""

        url = f"{BASE_URL}/technical_processes_compound?part_obj={object_id}"
        response = requests.get(url)
        if response.status_code != 200:
            return []

        data = response.json().get('results', [])

        results = []
        for item in data:
            proj_obj = item.get('proj_obj')
            proj_obj_type = item.get('proj_obj_type')
            #part_obj_type = item.get('part_obj_type')  # тип объекта, указывается таблица для этого объекта

            # Получение описания объекта из конкретной таблицы (например, для articles, part_blanks и т.д.)
            obj = self.__get_object_description(proj_obj, proj_obj_type)

            if obj:
                results.append(obj)

        return results


    def __get_object_description(self, object, object_type):
        """Метод для получения детального описания объекта"""

        meta = TYPE_META.get(object_type)

        if not meta:
            return None

        type_object = meta.get('label') # понятное название типа объекта

        # Формируем URL
        if object_type == 'search/articles':
            url = f"{BASE_URL}{meta['endpoint']}?art_id={object}"
        else:
            url = f"{BASE_URL}{meta['endpoint']}?obj_version_id={object}"

        response = requests.get(url)
        if response.status_code != 200:
            return None

        data = response.json().get('results', [])
        if not data:
            return None

        obj = data[0]

        # Нормализация полей ответа
        return {
            'id': object,
            'type': object_type,
            'object_type': type_object,
            'extra': {
                field: LIFE_CYCLE_STEP_ID[obj.get(field)] if field == 'life_cycle_step_id' else obj.get(field) for field in meta.get('fields', [])
            }
        }


parents_children_service = ParentsChildrenService()

