# my_own_namespace.yandex_cloud_elk

Учебная Ansible-коллекция 1.0.0 для Linux. Содержит модуль my_own_module и роль write_text. Требуется ansible-core >= 2.20.0. Лицензия GPL-3.0-or-later, см. LICENSE.

## Установка и запуск

Из каталога, где лежит архив, выполните:

    ansible-galaxy collection install ./my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
    ansible-doc my_own_namespace.yandex_cloud_elk.my_own_module

Из корня клона с примерами:

    ansible-playbook -i localhost, -c local examples/site.yml
    ansible-playbook -i localhost, -c local examples/single_task.yml -e target_path=/tmp/my-collection-single.txt

## Модуль и роль

Модуль my_own_module принимает обязательные path (абсолютный путь на управляемом Linux-хосте) и content (точный текст UTF-8). Родительский каталог должен существовать, пользователь подключения должен иметь права на запись. Символьные ссылки и каталоги вместо файла отклоняются. Модуль поддерживает --check. При совпадении байтов changed=false; перевод строки автоматически не дописывается.

Роль write_text вызывает модуль один раз. Переменная write_text_path по умолчанию указывает на my_own_collection_demo.txt в домашнем каталоге пользователя управляемого узла; требуется gather_facts: true. По умолчанию write_text_content содержит строку «Привет из роли write_text!» с завершающим переводом строки. Обе переменные можно переопределить в play, inventory или через -e. Примеры: examples/site.yml и examples/single_task.yml.

## Проверка выполнения

[Отчёт и четыре скриншота](REPORT.md).

## Проверка выполнения

[Отчёт и четыре скриншота](REPORT.md).
