import random

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from .models import Ticket, WinningNumber


# 회원가입
def signup_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        # 중복 아이디 체크
        if User.objects.filter(username=username).exists():

            return render(request, 'lotto/signup.html', {
                'error': '이미 존재하는 아이디입니다.'
            })

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('/lotto/login/')

    return render(request, 'lotto/signup.html')


# 로그인
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # 관리자 계정
            if user.is_staff:
                return redirect('/lotto/adminpage/')

            # 일반 사용자
            else:
                return redirect('/lotto/user/')

        else:

            return render(request, 'lotto/login.html', {
                'error': '아이디 또는 비밀번호가 틀렸습니다.'
            })

    return render(request, 'lotto/login.html')


# 로그아웃
def logout_view(request):

    logout(request)

    return redirect('/lotto/login/')


# 첫 화면
def index(request):

    return render(request, 'lotto/index.html')


# 일반 사용자 페이지
def user_home(request):

    return render(request, 'lotto/user_home.html')


# 관리자 페이지
def admin_home(request):

    return render(request, 'lotto/admin_home.html')


# 자동 로또 구매
def auto_lotto(request):

    if request.method == 'POST':

        numbers = random.sample(range(1, 46), 6)

        numbers.sort()

        Ticket.objects.create(
            user=request.user,
            round=Ticket.objects.count() + 1,
            numbers=str(numbers),
            is_auto=True
        )

        return render(request, 'lotto/user_home.html', {
            'numbers': numbers
        })

    return redirect('/lotto/user/')


# 수동 로또 구매
def manual_lotto(request):

    if request.method == 'POST':

        numbers = request.POST.get('numbers')

        try:

            # 문자열 → 리스트
            number_list = [int(n) for n in numbers.split(',')]

            number_list.sort()

            # 번호 개수 검사
            if len(number_list) != 6:

                return render(request, 'lotto/user_home.html', {
                    'error': '번호는 6개 입력해야 합니다.'
                })

            Ticket.objects.create(
                user=request.user,
                round=Ticket.objects.count() + 1,
                numbers=str(number_list),
                is_auto=False
            )

            return render(request, 'lotto/user_home.html', {
                'numbers': number_list
            })

        except:

            return render(request, 'lotto/user_home.html', {
                'error': '올바른 형식으로 입력하세요.'
            })

    return redirect('/lotto/user/')


# 구매 내역 조회
def history(request):

    tickets = Ticket.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'lotto/history.html', {
        'tickets': tickets
    })

def admin_history(request):

    tickets = Ticket.objects.all().order_by('-created_at')

    return render(request, 'lotto/admin_history.html', {
        'tickets': tickets
    })

# 당첨 번호 생성 (관리자)
def create_winning(request):

    numbers = random.sample(range(1, 46), 6)

    numbers.sort()

    WinningNumber.objects.create(
        numbers=str(numbers)
    )

    return render(request, 'lotto/result.html', {
        'winning': numbers
    })


# 당첨 결과 확인
def result(request):

    winning = WinningNumber.objects.last()

    # 당첨번호 없을 경우
    if winning is None:

        return render(request, 'lotto/result.html', {
            'message': '아직 관리자가 당첨 번호를 생성하지 않았습니다.'
        })

    tickets = Ticket.objects.filter(user=request.user)

    win_numbers = eval(winning.numbers)

    results = []

    for t in tickets:

        try:

            user_numbers = eval(t.numbers)

            match_count = len(
                set(win_numbers) & set(user_numbers)
            )

            results.append({
                'ticket': t,
                'match': match_count
            })

        except:
            continue

    return render(request, 'lotto/result.html', {
        'winning': win_numbers,
        'results': results
    })