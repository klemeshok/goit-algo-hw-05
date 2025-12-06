# Лемешок Костянтин. Домашнє завдання 5 курсу "Алгоритми та структури даних"

# Завдання 3

# Порівняйте ефективність алгоритмів пошуку підрядка: Боєра-Мура, Кнута-Морріса-Пратта та Рабіна-Карпа на основі двох текстових файлів (article_1.txt, article_2.txt). Використовуючи timeit, треба виміряти час виконання кожного алгоритму для двох видів підрядків: одного, що дійсно існує в тексті, та іншого — вигаданого (вибір підрядків за вашим бажанням). На основі отриманих даних визначте найшвидший алгоритм для кожного тексту окремо та в цілому.

# Критерії прийняття:
# Програмно реалізовано алгоритми пошуку підрядка: Боєра-Мура, Кнута-Морріса-Пратта та Рабіна-Карпа.
# На основі виконання кожного з трьох алгоритмів визначено найшвидший алгоритм для кожного з двох текстів.
# Зроблено висновки щодо швидкостей алгоритмів для кожного тексту окремо та в цілому. Висновки оформлено у вигляді документа формату markdown.


import timeit
import os
from hw05_task03_helpers import kmp_search, boyer_moore_search, rabin_karp_search


def load_text(filename):
    """
    Loads text from a file located in the specific directory.
    """
    base_path = "hw05_task03_articles"
    file_path = os.path.join(base_path, filename)
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return ""

def benchmark_search(algorithm, text, pattern, name):
    """
    Measures execution time of a search algorithm.
    """
    # Using a lambda to pass arguments to the function within timeit
    timer = timeit.Timer(lambda: algorithm(text, pattern))
    # Execute 10 loops, take the average (or sum)
    execution_time = timer.timeit(number=10)
    return execution_time

def run_comparison():
    # Load articles
    article_1 = load_text("article_1.txt")
    article_2 = load_text("article_2.txt")
    
    if not article_1 or not article_2:
        return

    # Define test patterns
    # Article 1: "Algorithms" theme
    patterns_1 = {
        "Existing": "алгоритм",
        "Fake": "фрактальна геометрія"
    }
    
    # Article 2: "Databases/Recommender Systems" theme
    patterns_2 = {
        "Existing": "рекомендаційн",
        "Fake": "нейронна мережа"
    }

    algorithms = [
        ("Boyer-Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin-Karp", rabin_karp_search)
    ]

    results = {}

    print(f"{'Algorithm':<15} | {'Text':<10} | {'Pattern Type':<10} | {'Time (sec)':<15}")
    print("-" * 60)

    # Process Article 1
    for algo_name, algo_func in algorithms:
        for p_type, pattern in patterns_1.items():
            time_taken = benchmark_search(algo_func, article_1, pattern, algo_name)
            print(f"{algo_name:<15} | Article 1  | {p_type:<10} | {time_taken:.5f}")
            results[(algo_name, "Article 1", p_type)] = time_taken

    print("-" * 60)

    # Process Article 2
    for algo_name, algo_func in algorithms:
        for p_type, pattern in patterns_2.items():
            time_taken = benchmark_search(algo_func, article_2, pattern, algo_name)
            print(f"{algo_name:<15} | Article 2  | {p_type:<10} | {time_taken:.5f}")
            results[(algo_name, "Article 2", p_type)] = time_taken

if __name__ == "__main__":
    run_comparison()