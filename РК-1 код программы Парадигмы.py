#Класс, описывающий раздел
class Razdel:
    def __init__(self, id_razdel, nazvanie, stranicy, id_document):
        self.id_razdel = id_razdel
        self.nazvanie = nazvanie
        self.stranicy = stranicy
        self.id_document = id_document

#Класс, описывающий документ
class Document:
    def __init__(self, id_document, nazvanie):
        self.id_document = id_document
        self.nazvanie = nazvanie

#Класс для связи многие-ко-многим (разделы и документы)
class RazdelyDocumenta:
    def __init__(self, id_razdel, id_document):
        self.id_razdel = id_razdel
        self.id_document = id_document


documents = [
    Document(1, 'Акт проверки'),
    Document(2, 'Бюджетный отчет'),
    Document(3, 'Аналитическая записка'),
    Document(4, 'Анкета сотрудника'),
    Document(5, 'Техническое задание'),
]

razdely = [
    Razdel(1, 'Введение', 2, 1),
    Razdel(2, 'Основная часть', 5, 1),
    Razdel(3, 'Заключение', 1, 1),
    Razdel(4, 'Введение', 3, 3),
    Razdel(5, 'Анализ', 10, 3),
    Razdel(6, 'Выводы', 2, 3),
    Razdel(7, 'Личные данные', 1, 4),
    Razdel(8, 'Общие положения', 4, 5),
]

razdely_documenta = [
    RazdelyDocumenta(1, 1),
    RazdelyDocumenta(2, 1),
    RazdelyDocumenta(3, 1),
    RazdelyDocumenta(4, 3),
    RazdelyDocumenta(5, 3),
    RazdelyDocumenta(6, 3),
    RazdelyDocumenta(7, 4),
    RazdelyDocumenta(8, 5),
]


# Задание Г1. Документы, начинающиеся на "А", и их разделы (один-ко-многим)
def res_11(razdely, documents):
    result = []
    for d in documents:
        if d.nazvanie.startswith('А'):
            doc_razdely = list(filter(lambda r: r.id_document == d.id_document, razdely))
            razdel_names = [r.nazvanie for r in doc_razdely]
            result.append((d.nazvanie, razdel_names))

    print('Задание 1. Документы, начинающиеся на "А", и их разделы.')
    for doc_name, razdel_list in result:
        print(f"{doc_name}: {', '.join(razdel_list)}")
    print()


# Задание Г2. Максимальное количество страниц в каждом документе (один-ко-многим)
def res_12(razdely, documents):
    print('Задание 2. Максимальное количество страниц в документах.')
    doc_max_pages = []
    for doc in documents:
        doc_razdely = list(filter(lambda r: r.id_document == doc.id_document, razdely))
        if len(doc_razdely) > 0:
            stranicy = [r.stranicy for r in doc_razdely]
            max_stranicy = max(stranicy)
            doc_max_pages.append((doc.nazvanie, max_stranicy))

    for name, max_pages in sorted(doc_max_pages, key=lambda x: x[1], reverse=True):
        print(f"{name}: {max_pages} стр.")
    print()


# Задание Г3. Все связанные документы и разделы (многие-ко-многим)
def res_13(razdely_documenta, razdely, documents):
    print('Задание 3. Все связанные документы и разделы.')
    result = []
    for rd in razdely_documenta:
        razdel = next(r for r in razdely if r.id_razdel == rd.id_razdel)
        document = next(d for d in documents if d.id_document == rd.id_document)
        result.append((razdel.nazvanie, document.nazvanie))

    for razdel_name, doc_name in sorted(result, key=lambda x: x[1]):
        print(f"{doc_name} - {razdel_name}")
    print()


if __name__ == "__main__":
    res_11(razdely, documents)
    res_12(razdely, documents)
    res_13(razdely_documenta, razdely, documents)