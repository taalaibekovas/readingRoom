from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from post.views import main_page, post_view, post_detail_view, hashtags_list_view, post_create_view, post_update_view, comment_create_view
from user.views import register_form_view, login_view, profile_view, logout_view, veryfy_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', main_page),
    path('post/', post_view, name='post_list'),
    path('post/create', post_create_view),
    path('post/<int:post_id>/update/', post_update_view, name='post_update'),
    path('post/<int:post_id>/', post_detail_view, name='post_detail'),
    path('post/<int:post_id>/comment/', comment_create_view, name='comment_create'),
    path('hashtags/', hashtags_list_view),

    path('register/', register_form_view, name='register'),
    path('login/', login_view, name='login'),
    path('profile/', profile_view, name='profile'),
    path('logout/', logout_view, name='logout'),
    path('veryfy/', veryfy_view, name='veryfy')

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

