from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db.models import Q
from post.models import Post, Comment, Hashtags
from post.forms import PostCreateForm, PostCreateForm2, CommentCreateForm
from django.contrib.auth.decorators import login_required

def main_page(request):
    if request.method == "GET":
        return render(request, 'index.html')

def post_view(request):
    if request.method == 'GET':
        search = request.GET.get('search', '')
        sort = request.GET.get('sort', 'created_at')
        hashtag = request.GET.get('hashtag')
        page = request.POST.get('page', 1)
        posts = Post.objects.all().exclude(user=request.user)

        if search:
            posts = posts.filter(
                Q(title__contains=search) | 
                Q(content__contains=search)
            )
        if sort:
            posts = posts.order_by(sort)
        if hashtag:
            posts = posts.filter(hashtags__id=hashtag)

        limit = 3
        max_pages = posts.__len__() / limit 

        if round(max_pages) < round(max_pages):
            max_pages = round(max_pages) + 1
        else:
            max_pages = round(max_pages)

        start = (int(page) - 1) * limit
        end = start + limit

        posts = posts[start:end]

        hashtags = Hashtags.objects.all()
        context = {'posts': posts, 'hashtags': hashtags, 'max_pages': range(1, max_pages + 1 )}
        
        return render(request, 
                'post/list.html',
                context=context
        )

def post_detail_view(request, post_id):
    if request.method == 'GET':
        form = CommentCreateForm()
        try:
            post = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return render(request, 'errors/404.html')

        has_change_permission = (post.user == request.user)
        context = {'post': post, 'comment_form': form, 'has_change_permission': has_change_permission}

        return render (request, 'post/detail.html',
                      context=context)

@login_required
def post_create_view(request):
    if request.method == 'GET':
        context = {
            'form': PostCreateForm2()
        }
        return render(request, 'post/create.html', context=context)
    
    elif request.method == 'POST':
        form = PostCreateForm2(request.POST, request.FILES)

        if form.is_valid():
            # Post.objects.create(**form.cleaned_data)
            form.save()
            return redirect('post_list')
        
        context = {
            'form': form
        }

        return render(request, 'post/create.html', context=context)

@login_required
def post_update_view(request, post_id):
    try:
        post = Post.objects.get(id=post_id)
    except Post.DoesNotExist:
        return render(request, 'errors/404.html')

    if post.user != request.user:
        return HttpResponse('Permission denied', status=403)
    
    if request.method == 'GET':
        form = PostCreateForm2(instance=post)
        return render(request, 'post/update.html', {'form': form})
    elif request.method == 'POST':
        form = PostCreateForm2(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_detail', post_id=post_id)
        return render(request, 'post/update.html', {'form': form})
     
def comment_create_view(request, post_id):
    if request.method == 'POST':
        form = CommentCreateForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post_id = post_id
            comment.user = request.user
            comment.save()

        return redirect('post_detail', post_id=post_id)
    
def hashtags_list_view(request):
    if request.method == 'GET':
        hashtags = Hashtags.objects.all()

    return render(request, 'hashtags/list.html',
                  context={'hashtags': hashtags})

