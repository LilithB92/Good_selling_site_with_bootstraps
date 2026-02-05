import os
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from typing import Any
from urllib.parse import urlparse, parse_qs

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):

    def __get_index(self) -> str:
        """
        Метод возвращает контент главной страницы
        :return: контент главной страницы
        """
        filepath = os.path.join(self.base_directory_name(), "html", "main.html")
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        head = self.__get_head()
        html_content = head + "\n" + content
        return html_content

    def __get_head(self) -> Any:
        """
        Метод возвращает head и sidebar страниц
        :return: head и sidebar страниц
        """
        filepath = os.path.join(self.base_directory_name(), "html", "menu_navbar.html")
        try:
            with open(filepath, "r", encoding="utf-8") as head_file:
                head = head_file.read()
                return head
        except FileNotFoundError:
            print(f"Error: The file '{filepath}' was not found.")
            return "Article not found!"
        except Exception as e:
            print(f"An error occurred: {e}")
            return "Article not found!"

    def __get_article_content(self, page_address: str) -> str:
        """
        Метод получает имя html файла и возвращает его контент
        :param page_address: имя html файла
        :return: возвращает контент, то html файла, чья имя page_address
        """
        filepath = os.path.join(self.base_directory_name(), "html", page_address + ".html")
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                html_content = f.read()
            print("HTML content read successfully:")

            return html_content
        except FileNotFoundError:
            print(f"Error: The file {filepath} was not found.")
            return "Article not found!"
        except Exception as e:
            print(f"An error occurred: {e}")
            return "Article not found!"

    def __get_blog_article(self, page_address: str) -> str:
        """
        Метод возвращает html файл age_address страницы
        :param page_address:имя контента html файла
        :return: html файл age_address страницы
        """
        head = self.__get_head()
        html_content = self.__get_article_content(page_address)
        html_page = head + "\n" + html_content
        return html_page

    def do_GET(self) -> None:
        """
        Метод выполняет get запрос
        :return: None
        """
        query_components = parse_qs(urlparse(self.path).query)
        page_address = query_components.get("page")
        page_content = self.__get_index()
        if page_address:
            page_content = self.__get_blog_article(page_address[0])
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(bytes(page_content, "utf-8"))

    @staticmethod
    def base_directory_name() -> Any:
        """
        Метод вернёт корневой путь
        :return: корневой путь
        """
        return Path(__file__).resolve().parent.parent
