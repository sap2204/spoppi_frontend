from typing import Union

from core.routers.schemas import BaseSchemaIn


class ArticleSchema(BaseSchemaIn):
    art_id: Union[int, str, None] = ''
    isp_code: Union[str, None] = ''
    designatio: Union[str, None] = ''
    name: Union[str, None] = ''
    okp_code: Union[str, None] = ''
    imbase_key: Union[str, None] = ''
    purchased: Union[str, None] = ''
    massa: Union[str, None] = ''
    mu_id: Union[int, str, None] = ''
    note: Union[str, None] = ''
    litera: Union[str, None] = ''
    art_ver_id: Union[int, str, None] = ''
    author: Union[int, str, None] = ''
    chkindate: Union[str, None] = ''
    modifdate: Union[str, None] = ''
    doc_id: Union[int, str, None] = ''
    modifuser_id: Union[str, None] = ''
    section_id: Union[int, str, None] = ''
    desname_for_find: Union[str, None] = ''
    guid: Union[str, None] = ''
    a_class: Union[str, None] = ''
