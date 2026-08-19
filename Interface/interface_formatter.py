from abc import ABC, abstractmethod


class Formatter(ABC):
    @abstractmethod
    def format(self, text: str) -> str:
        pass


class PlainTextFormatter(Formatter):
    def format(self, text: str) -> str:
        return text

class JsonFormatter(Formatter):
    def format(self, text: str) -> str:
        return f'{{"text": "{text}"}}'


class Logger:
    def __init__(self, formatter: Formatter):
        self.formatter = formatter

    def log(self, text: str):
        formatted_text = self.formatter.format(text)
        print(formatted_text)


if __name__ == "__main__":
    plain_formatter = PlainTextFormatter()
    json_formatter = JsonFormatter()

    logger1 = Logger(plain_formatter)
    logger1.log("This is a plain text log.")

    logger2 = Logger(json_formatter)
    logger2.log("This is a JSON formatted log.")