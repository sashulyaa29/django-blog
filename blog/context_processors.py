from .models import Category

def get_categories(request):
	"""
    Контекстный процессор для всех категорий блога.
    Возвращает словарь {'categories': <QuerySet>} для использования в шаблонах.
    """
	categories = Category.objects.all()
	return dict(categories=categories)