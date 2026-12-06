# write_text

Роль из коллекции my_own_namespace.yandex_cloud_elk создаёт или обновляет один UTF-8-файл. Поддерживает check mode, повторное применение не меняет неизменённый файл.

| Переменная | Значение по умолчанию |
|---|---|
| write_text_path | Домашний каталог целевого пользователя (факт user_dir) + /my_own_collection_demo.txt |
| write_text_content | Привет из роли write_text! и перевод строки |

Требования: Linux, существующий родительский каталог, доступ на запись. Для стандартного пути включите gather_facts. Пример playbook: ../../examples/site.yml.
