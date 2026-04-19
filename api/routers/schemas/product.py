from typing import Union

from core.routers.schemas import BaseSchemaIn


class ProductSchema(BaseSchemaIn):
    id_prod: Union[int, str, None] = ''
    name: Union[str, None] = ''
    designation: Union[str, None] = ''
    type_prod: Union[int, str, None] = ''
    id_art: Union[int, str, None] = ''
    version_prod: Union[int, str, None] = ''
    id_user_work: Union[int, str, None] = ''
    version_pp: Union[int, str, None] = ''
    imbase_key: Union[str, None] = ''
    rasc: Union[str, None] = ''
    shop_m: Union[str, None] = ''
    shop_g: Union[str, None] = ''
    area_m: Union[str, None] = ''
    purchased: Union[str, None] = ''
    producer: Union[str, None] = ''
    name2: Union[str, None] = ''
    okp_code: Union[str, None] = ''
    performance_prod: Union[str, None] = ''
    functional_group_code: Union[str, None] = ''
