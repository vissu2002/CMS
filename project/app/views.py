from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView
from .models import Post

# ✅ Post List View – shows all posts
class PostListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = 'post_list.html'  # your HTML template path
    context_object_name = 'posts'        # name used in template
    login_url = '/login/'                # redirect if user not logged in

    # (Optional) Only show published posts
    def get_queryset(self):
        return Post.objects.filter(published=True).order_by('-created')


# ✅ Post Detail View – shows individual post details
class PostDetailView(LoginRequiredMixin, DetailView):
    model = Post
    template_name = 'post_detail.html'
    context_object_name = 'post'
    login_url = '/login/'                # redirect if user not logged in
