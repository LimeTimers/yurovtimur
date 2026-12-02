# TODO Найдите количество книг, которое можно разместить на дискете

One_symbol_in_bytes = 4
Symbols_in_stroke = 25
Strokes_in_page = 50
Pages_in_book = 100
Disket_memory = 1.44

One_book = One_symbol_in_bytes*Symbols_in_stroke*Strokes_in_page*Pages_in_book

Disket_memory_in_bytes = Disket_memory*1024*1024

Amount_of_books = Disket_memory_in_bytes//One_book

print("Количество книг, помещающихся на дискету:", int(Amount_of_books))
