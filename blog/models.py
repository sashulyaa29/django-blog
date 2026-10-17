from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
	category_name = models.CharField(max_length=50, unique=True, verbose_name="Название категории")
	created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
	updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

	class Meta:
		verbose_name = "Категория"
		verbose_name_plural = "Категории"

	def __str__(self):
		return self.category_name

STATUS_CHOICES = (
	('Draft', 'Черновик'),
	('Published', 'Опубликовано')
)

class Post(models.Model):
	title = models.CharField(max_length=100, verbose_name="Заголовок")
	slug = models.SlugField(max_length=150, unique=True, blank=True, verbose_name="Slug")
	category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
	author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
	image = models.ImageField(upload_to='uploads/%Y/%m/%d/', verbose_name="Изображение")
	short_description = models.TextField(max_length=500, verbose_name="Краткое описание")
	body = models.TextField(max_length=200, verbose_name="Текст поста")
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Draft', verbose_name="Статус")
	is_featured = models.BooleanField(default=False, verbose_name="Рекомендованный пост")
	created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
	updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

	class Meta:
		verbose_name = "Пост"
		verbose_name_plural = "Посты"

	def __str__(self):
		return self.title

class Comment(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
	post = models.ForeignKey(Post, on_delete=models.CASCADE, verbose_name="Пост")
	comment = models.TextField(max_length=250, verbose_name="Комментарий")
	created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
	updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

	class Meta:
		verbose_name = "Комментарий"
		verbose_name_plural = "Комментарии"

	def __str__(self):
		return self.comment