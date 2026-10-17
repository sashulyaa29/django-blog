from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from blog.models import Post, Category, Comment
from django.db.models import Q

# Create your views here.
def posts_by_category(request, category_id):
	# Получает все посты, относящиеся к категории с идентификатором category_id
	posts = Post.objects.filter(status='Published', category=category_id)

	# Если хотим проверить существование категории вручную
	# try:
	# 	category = Category.objects.get(pk=category_id)
	# except:
	# 	return redirect('home')

	# Более удобный способ, использовать get_object_or_404
    # Если объект не найден, Django автоматически покажет страницу 404
	category = get_object_or_404(Category, pk=category_id)

	context = {
		'posts': posts,
		'category': category,
	}

	return render(request, 'posts_by_category.html', context)

def detail(request, slug):
	single_post = get_object_or_404(Post, slug=slug, status='Published')

	if request.method == 'POST':
		comment = Comment()
		comment.user = request.user
		comment.post = single_post
		comment.comment = request.POST['comment']
		comment.save()
		return redirect('detail', slug=single_post.slug)

	comments = Comment.objects.filter(post=single_post)

	context = {
		'single_post': single_post,
		'comments': comments,
	}

	return render(request, 'detail.html', context)

def search(request):
	query = request.GET.get('q')
	posts = Post.objects.filter(Q(title__icontains=query) | Q(short_description__icontains=query) | Q(body__icontains=query), status='Published')

	context = {
		'query': query,
		'posts': posts,
	}
	
	return render(request, 'search.html', context)