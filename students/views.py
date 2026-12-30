from django.contrib import messages
from django.shortcuts import render, redirect , get_object_or_404
from .models import Member
from .forms import MemberForm


def member_list(request):
    members = Member.objects.order_by('full_name')

    return render(
        request,
        'member_list.html',
        {'members': members}
    )


def member_edit(request, pk):
    member = get_object_or_404(Member, pk=pk)

    if request.method == 'POST':
        form = MemberForm(
            request.POST,
            request.FILES,
            instance=member
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Member modified.')
            return redirect('member_list')

    else:
        form = MemberForm(instance=member)

    return render(
        request,
        'register.html',
        {'form': form, 'title': 'Modify a member'}
    )


def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)

    if request.method == 'POST':
        if member.picture:
            member.picture.delete(save=False)

        member.delete()
        messages.success(request, 'Member deleted.')

        return redirect('member_list')

    return render(
        request,
        'member_confirm_delete.html',
        {'member': member}
    )


def register(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('register')

    else:
        form = MemberForm()

    return render(request, 'register.html', {
        'form': form
    })
