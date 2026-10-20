from django.db import models

class Hashtags(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.id} - {self.title}'

class Post(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='posts', null=True)
    photo = models.ImageField(upload_to="post_photos/%Y/%m/%d", blank=True, null=True)
    title = models.CharField(max_length=100)
    content = models.TextField(null=True, blank=True)
    rate = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    hashtags = models.ManyToManyField(Hashtags, blank=True, related_name='posts')

    def __str__(self):
        return f'{self.id} - {self.title}'

class Comment(models.Model):
    user = models.ForeignKey(
        'auth.User', on_delete=models.CASCADE, related_name="comments", null=True
    )
    post = models.ForeignKey(
        "post.Post",
        on_delete=models.CASCADE,
        related_name='comments'
    )
    text = models.TextField()
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.id} - {self.text[:10]}'

class PostInfo(models.Model):
    post = models.OneToOneField('post.Post', on_delete=models.CASCADE, related_name='info')