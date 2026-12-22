from django.core.paginator import Paginator # пагинация отдельно

POSTS_PER_PAGE = 10 # 10 постов на страницу

def paginate(request, queryset, per_page=POSTS_PER_PAGE):
    paginator = Paginator(queryset, per_page) # номер страницы из GET (?page=2) и возвращаем Page-объект
    page_number = request.GET.get('page')
    return paginator.get_page(page_number)