import argparse
import logging
import sys
from pathlib import Path

from src.textcli import Analyzer, Processor
from src.textcli.factories import create_replacer, create_prefix_adder, create_word_filter

def setup_logging():
    log_dir = Path("data")
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "app.log"
    
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    return logging.getLogger("textcli")

def main() -> int:
    logger = setup_logging()
    
    parser = argparse.ArgumentParser(description="Утилита для обработки текста")
    
    parser.add_argument("-i", "--input", required=True, type=Path, help="Путь к входному файлу")

    parser.add_argument("-o", "--output", default=Path("data/output.txt"), type=Path, help="Путь к выходному файлу")

    parser.add_argument("-m", "--mode", choices=["process", "analyze"], default="process", help="Режим: process (обработка) или analyze (анализ)")

    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")
    

    parser.add_argument("--replace-old", type=str, help="Строка для замены")
    parser.add_argument("--replace-new", type=str, help="Строка замены")
    parser.add_argument("--prefix", type=str, help="Префикс для каждой строки")
    parser.add_argument("--min-length", type=int, help="Минимальная длина слова")

    args = parser.parse_args()

    if args.verbose:
        print(f"Запуск в режиме: {args.mode}")
        logger.info(f"Запуск в режиме: {args.mode}")

    input_path: Path = args.input


    

    if not input_path.exists() or input_path.is_dir():
        logger.error(f"Файл не найден или это папка: {input_path}")
        print(f"Ошибка: Файл не найден или это папка: {input_path}", file=sys.stderr)
        return 1  


    try:
        text = input_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        logger.error("Битый формат файла")
        print("Ошибка: Битый формат (не текст UTF-8)", file=sys.stderr)
        return 3  


    if len(text) == 0:
        logger.warning("Входной файл пуст")
        print("Предупреждение: Входной файл пуст.")


    transformers = []
    if args.replace_old and args.replace_new:
        transformers.append(create_replacer(args.replace_old, args.replace_new))
    if args.prefix:
        transformers.append(create_prefix_adder(args.prefix))
    if args.min_length:
        transformers.append(create_word_filter(args.min_length))

    if not transformers:
        logger.warning("Фильтры не заданы. Текст скопирован без изменений.")
        print("Предупреждение: Фильтры не заданы.")

    logger.info(f"Загружено {len(text)} символов.")


    
    if args.mode == "process":
        processor = Processor(transformers)
        result_text = processor.process(text)
        
        output_path: Path = args.output

        output_path.parent.mkdir(parents=True, exist_ok=True)
        

        try:
            output_path.write_text(result_text, encoding="utf-8")
            logger.info(f"Успешно сохранено в {output_path}")
            if args.verbose: print(f"Сохранено в {output_path}")
        except PermissionError:
            logger.error(f"Нет прав на запись в {output_path}")
            print("Ошибка: Нет прав на запись", file=sys.stderr)
            return 2  

    elif args.mode == "analyze":
        analyzer = Analyzer(text)
        for t in transformers:
            analyzer(t)
        print(analyzer)
        logger.info("Анализ завершен.")

    logger.info("Работа программы завершена успешно.")
    return 0

if __name__ == "__main__":
    sys.exit(main())