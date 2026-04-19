"""
Модуль, в котором описывается объекты
(эндпоинты, по которым забираются данные, названия типов объектов, забираемые поля объектов.

Приведена расшифровка кодов шага жизненного цикла
"""


# Соответствие типа объекта с эндпоинтом и названием типа
TYPE_META = {
    'search/articles': {
        'endpoint': '/ips_articles',
        'label': 'Изделие',
        'fields': ['designatio', 'name']
    },
    'search/ips_assembled_units': {
        'endpoint': '/v2/ips_assembled_units',
        'label': 'Сборка',
        'fields': ['designation', 'title', 'obj_id', 'obj_version_id', 'base_obj_id', 'life_cycle_step_id']
    },
    'search/ips_component_units': {
        'endpoint': '/v2/ips_component_units',
        'label': 'Компоненты',
        'fields': ['designation', 'name', 'obj_id', 'obj_version_id', 'base_obj_id', 'life_cycle_step_id']
    },
    'search/ips_operation_rationings': {
        'endpoint': '/ips_operation_rationings',
        'label': 'Нормирование операций',
        'fields': ['designation', 'name', 'obj_id', 'obj_version_id', 'time_preparation_final', 'time_unit', 'time_per_piece', 'life_cycle_step_id']
    },
    'search/ips_operations': {
        'endpoint': '/ips_operations',
        'label': 'Операции',
        'fields': ['designation', 'name', 'obj_id', 'obj_version_id', 'area_name', 'workshop_number', 'life_cycle_step_id']
    },
    'search/ips_part_blanks': {
        'endpoint': '/v2/ips_part_blanks',
        'label': 'Заготовки',
        'fields': ['designation', 'name', 'obj_id', 'obj_version_id', 'dimensions', 'life_cycle_step_id']
    },
    'search/ips_processing_routes': {
        'endpoint': '/ips_processing_routes',
        'label': 'Маршрут обработки',
        'fields': ['designation', 'name', 'obj_id', 'obj_version_id', 'default_route', 'life_cycle_step_id']
    },
    'search/ips_technical_processes': {
        'endpoint': '/ips_technical_processes',
        'label': 'Тех. процесс',
        'fields': ['designation', 'name', 'obj_id', 'obj_version_id', 'base_version', 'life_cycle_step_id']
    },
    'search/ips_transitions': {
        'endpoint': '/v2/ips_transitions',
        'label': 'Переходы',
        'fields': ['designation', 'name', 'obj_id', 'obj_version_id', 'life_cycle_step_id']
    },
    'search/ips_workshop_entries': {
        'endpoint': '/ips_workshop_entries',
        'label': 'Цехозаходы',
        'fields': ['designation', 'name', 'obj_id', 'obj_version_id', 'workshop', 'area', 'life_cycle_step_id']
    }
}


# Расшифровка кодов шагов жизненного цикла
LIFE_CYCLE_STEP_ID = {
    1012: 'В разработке',
    1013: 'Аннулирован',
    1014: 'На согласовании',
    1015: 'Выпущен',
    1016: 'Утвержден',
    1017: 'Удален',
    1018: 'Вытеснен новой версией (Хранение)',
    1050: 'В разработке',
    1055: 'Вытеснен новой версией (Хранение)',
    1056: 'На согласовании',
    1058: 'Выпущен',
    1162: 'Выпущен по ПИ',
    1190: 'Выпущен по эскизу',
    1191: 'Хранение эскизной версии',
    1202: 'Выпущен по эскизу',
    1203: 'Хранение эскизной версии',
    10000: 'Создание объекта'
}