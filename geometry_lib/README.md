# geometry-lib

Библиотека для расчёта площадей геометрических фигур.

## Установка
1. Установить локально из собранного wheel/sdist.

Сначала в корне пакета выполните:
```bash
python -m pip install --upgrade build
python -m build  
```

Затем в нужном проекте
```bash
pip install /path/to/geometry_lib-0.1.0-py3-none-any.whl
# илиp
pip install /path/to/dist/geometry-lib-0.1.0.tar.gz
```

2. Во время разработки: editable install

В корне выполните:

```bash
pip install -e .
```

## Тесты

Для запуска тестов введите команду, где в качестве <test_name> укажите название файла с тестами, который хотите запустить.

```bash
python -m tests.shapes_tests.<test_name> -v
```