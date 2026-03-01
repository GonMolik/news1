#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NewsPortal.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()

from django.contrib.auth.models import User

user1 = User.objects.create_user('user1', password='password123')
user2 = User.objects.create_user('user2', password='password123')

from NewsPortal.models import Author
author1 = Author.objects.create(user=user1, rating=0)
author2 = Author.objects.create(user=user2, rating=0)

from NewsPortal.models import Category
category1 = Category.objects.create(name='Спорт')
category2 = Category.objects.create(name='Политика')
category3 = Category.objects.create(name='Образование')
category4 = Category.objects.create(name='Технологии')

from NewsPortal.models import Post
post1 = Post.objects.create(
    author=author1,
    post_type='article',  # статья
    title='Достижения в спорте',
    text='Текст статьи о спортивных достижениях...',
    rating=0
)
post2 = Post.objects.create(
    author=author2,
    posttype='article',
    title='Инновации в образовании',
    text='Текст о новых методах обучения...',
    rating=0
)
post3 = Post.objects.create(
    author=author1,
    posttype='news',  # новость
    title='Политические события недели',
    text='Обзор главных политических событий...',
    rating=0
)

from NewsPortal.models import PostCategory
PostCategory.objects.create(post=post1, category=category1)
PostCategory.objects.create(post=post1, category=category3)
PostCategory.objects.create(post=post2, category=category3)
PostCategory.objects.create(post=post3, category=category2)

from NewsPortal.models import Comment
comment1 = Comment.objects.create(
    post=post1,
    user=user1,
    text='Отличная статья!',
    rating=0
)
comment2 = Comment.objects.create(
    post=post1,
    user=user2,
    text='Очень интересно!',
    rating=0
)
comment3 = Comment.objects.create(
    post=post2,
    user=user1,
    text='Полезно знать!',
    rating=0
)
comment4 = Comment.objects.create(
    post=post3,
    user=user2,
    text='Актуальная новость.',
    rating=0
)

post1.like()
post1.like()
post2.dislike()
comment1.like()
comment2.dislike()

author1.update_rating()
author2.update_rating()

best_author = Author.objects.order_by('-rating').first()
print(best_author.user.username, best_author.rating)

best_post = Post.objects.order_by('-rating').first()
print(
    best_post.created_at,
    best_post.author.user.username,
    best_post.rating,
    best_post.title,
    best_post.preview())

for comment in best_post.comment_set.all():
    print(comment.created_at, comment.user.username, comment.rating, comment.text)