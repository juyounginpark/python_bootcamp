#가변 인자를 가지는 함수에서 len() 함수 활용

def foo(*args):
    print('인자의 개수', len(args))
    print('인자들 :', args)

#lee() 함수는 문자열, 리스트, 튜플... 길이를 반환, 튜플로 전달 되기에 ...
foo(10, 20, 30)

