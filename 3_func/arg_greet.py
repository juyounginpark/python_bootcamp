#가변 인자를 갖는 함수

def greet(*names):
    for name in names:
        print('안녕하세요', name, '씨')


#tuple형식으로 파라미터 전달 ('박주영', '박우현', '고경민')
greet('박주영', '박우현', '고경민')
greet('김민우', '게이')

