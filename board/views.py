from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages as dj_messages
from .forms import RegisterForm, MessageForm
from .models import Message, BannedWord


def home(request):
    """首页：展示已通过审核的留言"""
    msg_list = (
        Message.objects
        .filter(status='approved')
        .select_related('author')
    )
    return render(request, 'board/home.html', {'msg_list': msg_list})


def register(request):
    """用户注册"""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            dj_messages.success(request, '注册成功，请登录！')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'board/register.html', {'form': form})


def check_banned_words(title, content):
    """检查标题和内容是否包含敏感词，返回命中的词列表"""
    text = (title or '') + (content or '')
    words = BannedWord.objects.values_list('word', flat=True)
    hit = []
    for w in words:
        if w and w.lower() in text.lower():
            hit.append(w)
    return hit


@login_required
def post_message(request):
    """发布留言：自动敏感词过滤"""
    if request.method == 'POST':
        form = MessageForm(request.POST, request.FILES)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.author = request.user
            # 自动敏感词检测
            hit = check_banned_words(msg.title, msg.content)
            if hit:
                msg.status = 'rejected'
                shown = '、'.join(hit[:5])
                msg.reject_reason = f'命中敏感词：{shown}'
                msg.save()
                dj_messages.error(
                    request,
                    f'你的留言含有违规内容（{shown}），已被自动拒绝。请修改后再发布。'
                )
                return redirect('home')
            msg.status = 'approved'
            msg.save()
            dj_messages.success(request, '发布成功！你的快乐已上墙 😊')
            return redirect('home')
    else:
        form = MessageForm()
    return render(request, 'board/post_message.html', {'form': form})


def message_detail(request, pk):
    """留言详情"""
    msg = get_object_or_404(Message, pk=pk)
    return render(request, 'board/message_detail.html', {'msg': msg})


@login_required
def like_message(request, pk):
    """点赞/取消点赞"""
    msg = get_object_or_404(Message, pk=pk)
    if request.user in msg.likes.all():
        msg.likes.remove(request.user)
    else:
        msg.likes.add(request.user)
    return redirect('message_detail', pk=pk)
