# 파이썬 시험 범위 정리 (00_io ~ 09_file)

> 예제 폴더의 내용을 주제별로 묶은 복습 노트입니다. 오타나 논리 오류가 있는 실습은 올바른 문법과 원리로 정리했습니다.

## 목차

1. 입출력
2. 자료형과 문자열
3. 연산자
4. 조건문과 반복문
5. 컬렉션
6. 함수
7. 모듈과 패키지
8. 클래스와 객체지향
9. 예외 처리
10. 파일과 JSON
11. 시험 직전 핵심 비교

---

## 1. 입출력 (00_io)

### 입력

- input()은 키보드 입력을 항상 문자열(str)로 돌려준다.
- 숫자로 계산하려면 int() 또는 float()로 변환한다.
- split()은 문자열을 나누고, map()은 각 항목에 함수를 적용한다.

~~~python
name = input()
age = int(input())
height = float(input())

# 공백으로 구분된 정수 세 개
a, b, c = map(int, input().split())

# 개수가 정해지지 않은 정수 여러 개
numbers = list(map(int, input().split()))
~~~

### 출력

~~~python
print("a", "b", sep=", ", end="!")
# a, b!
~~~

- sep은 출력값 사이의 문자열, end는 출력 끝에 붙일 문자열이다.
- 기본값은 sep=" ", end="\n"이다.

**주의:** a, b = map(int, input().split())은 입력값이 정확히 2개일 때 사용한다.

---

## 2. 자료형과 문자열 (01_datatype)

### 변수와 기본 자료형

- 파이썬은 변수에 값을 넣을 때 자료형이 정해지는 동적 타이핑 언어다. type(값)으로 확인한다.
- 기본 자료형: 정수 int, 실수 float, 불리언 bool, 문자열 str. None은 값이 없음을 나타낸다.
- 변수 이름은 문자, 숫자, 밑줄을 쓸 수 있지만 숫자로 시작할 수 없다. 대소문자를 구분하고 예약어는 변수명으로 쓸 수 없다.
- 값 맞바꾸기: a, b = b, a

### 숫자와 형 변환

~~~python
10 / 3    # 나눗셈: 실수 결과
10 // 3   # 몫: 3
10 % 3    # 나머지: 1
2 ** 3    # 거듭제곱: 8
~~~

- int(실수)는 소수 부분을 버린다. 반올림이 아니다.
- float는 이진 부동소수점으로 저장되어 0.1 + 0.2 == 0.3이 False일 수 있다.
- bin(), oct(), hex()는 정수를 각각 2·8·16진수 문자열로 표현한다. ord(문자)는 문자 코드, chr(정수)는 해당 문자다.

### 불리언과 참/거짓

- 비교 결과는 True 또는 False다.
- False로 취급되는 대표 값: False, 0, 0.0, 빈 문자열, 빈 컬렉션, None. 그 외 대부분은 True다.
- and/or는 왼쪽 결과만으로 결론이 나면 오른쪽을 평가하지 않는 단락 평가를 한다.
- None 여부는 값 is None 형태로 검사한다.

### 문자열

- 문자열은 작은따옴표 또는 큰따옴표로 만든다. 여러 줄은 삼중 따옴표를 쓴다.
- 문자열은 순서가 있어 인덱싱·슬라이싱이 가능하고, 불변(immutable)이어서 원소를 직접 바꿀 수 없다.
- 문자열 메소드와 연결 연산은 원본을 고치는 대신 새 문자열을 반환한다.

~~~python
s = "Python"
s[0]       # "P"
s[-1]      # "n"
s[1:4]     # "yth": 끝 인덱스 4는 포함하지 않음
s[:2]      # "Py"
s[::2]     # "Pto"
s[::-1]    # "nohtyP"
~~~

### 자주 쓰는 문자열 메소드

| 목적 | 메소드 | 기억할 점 |
|---|---|---|
| 길이 | len(s) | 글자 수 |
| 대소문자 | upper(), lower(), capitalize(), title() | 새 문자열 반환 |
| 공백·문자 제거 | strip(), lstrip(), rstrip() | 인자를 주면 해당 문자들을 양쪽/왼쪽/오른쪽에서 제거 |
| 찾기 | find(), index() | find는 없으면 -1, index는 ValueError |
| 개수 | count("x") | 등장 횟수 |
| 포함·시작·끝 | in, startswith(), endswith() | True/False |
| 바꾸기 | replace(이전, 새값[, 횟수]) | 새 문자열 반환 |
| 나누기·합치기 | split(), 구분자.join(값들) | 리스트로 나누고 문자열로 합침 |
| 문자 판별 | isdigit(), isalpha(), isspace(), islower(), isupper() | True/False |

~~~python
words = "apple,banana,kiwi".split(",")
text = " / ".join(words)
print(f"{text} / {3.14159:.2f} / {1234567:,}")
~~~

f-string은 f"..." 안에 변수를 넣고, :.2f처럼 출력 형식을 지정할 수 있다.

---

## 3. 연산자 (02_operator)

| 종류 | 연산자 | 예 |
|---|---|---|
| 산술 | +, -, *, /, //, %, ** | 10 // 3은 3 |
| 복합 대입 | +=, -=, *=, /=, //=, %=, **= | a += 1은 a = a + 1 |
| 비교 | ==, !=, <, <=, >, >= | 결과는 True/False |
| 논리 | and, or, not | 조건 조합 |
| 멤버십 | in, not in | 컬렉션 안에 있는지 |
| 비트 | &, |, ^, ~, <<, >> | 정수의 비트 단위 연산 |

- ==는 값이 같은지, is는 같은 객체인지 확인한다. 값 비교에는 보통 ==를 쓴다.
- 비교는 1 < x < 10처럼 이어 쓸 수 있다.
- 문자열 비교는 문자 순서에 따른 사전식 비교다.
- 조건 표현식: result = "짝수" if n % 2 == 0 else "홀수"
- 논리 연산은 단락 평가를 한다. 조건1 or 조건2에서 조건1이 참이면 조건2는 실행하지 않는다.

---

## 4. 조건문과 반복문 (03_control)

### 조건문

~~~python
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"
~~~

- 조건은 위에서부터 검사하고 처음 참인 블록 하나만 실행한다.
- match-case는 여러 값 중 하나를 처리할 때 쓴다. case _는 기본 처리다.

### 반복문

~~~python
i = 1
total = 0
while i <= 10:
    total += i
    i += 1

for i in range(5):          # 0, 1, 2, 3, 4
    print(i)
for i in range(1, 6):       # 1부터 5
    print(i)
for i in range(5, 0, -1):   # 5, 4, 3, 2, 1
    print(i)
~~~

- range(start, stop, step)는 stop을 포함하지 않는다.
- while은 조건이 참인 동안 반복한다. 반복 안에서 조건을 바꾸지 않으면 무한 반복할 수 있다.
- for는 문자열·리스트 등 반복 가능한 객체를 순회한다.
- break는 반복문을 끝낸다. continue는 현재 차례의 나머지를 건너뛰고 다음 차례로 간다.
- 반복문 뒤의 else는 break 없이 반복을 마쳤을 때 실행된다.
- continue를 쓸 때는 반복 변수 갱신을 주의한다. 갱신 전에 continue하면 같은 조건에서 무한 반복할 수 있다.
- 합계는 total = sum(range(1, 11))처럼 구할 수 있다. 반복문 안에 반복문을 둘 수도 있다.

---

## 5. 컬렉션 (04_collection)

### 자료형 비교

| 자료형 | 순서/인덱스 | 수정 가능 | 중복 | 생성 예 |
|---|---|---:|---:|---|
| 리스트 list | 있음 | 가능 | 허용 | [1, 2, 2] |
| 튜플 tuple | 있음 | 불가 | 허용 | (1, 2, 2) |
| 딕셔너리 dict | 삽입 순서 유지, 키로 조회 | 가능 | 키 중복 불가 | {"a": 1} |
| 집합 set | 순서 없음, 인덱스 불가 | 가능 | 불허 | {1, 2} |

공통 내장 함수: len(), sum(), min(), max(), sorted(). sorted()는 정렬된 새 리스트를 돌려준다.

### 리스트

- 순서가 있고 수정 가능하며 인덱싱·슬라이싱·반복·중복을 지원한다.
- 주요 메소드: append(끝에 하나 추가), extend(여러 요소를 펼쳐 추가), insert(위치에 삽입), remove(값으로 첫 항목 삭제), pop(인덱스로 삭제 후 반환; 생략 시 마지막), index, count, reverse, sort, clear, copy.
- append([x, y])는 리스트 하나를 추가하고, extend([x, y])는 x와 y를 각각 추가한다.
- sort()는 원본 리스트를 정렬하고 반환값은 None이다. sorted(a)는 새 리스트를 반환한다.
- copy()는 얕은 복사다. 중첩 리스트 내부까지 분리하려면 copy.deepcopy()를 쓴다.
- 언패킹: a, b = [1, 2]. 별표로 나머지를 받기: first, *middle, last = values.

### 리스트 컴프리헨션

~~~python
squares = [x ** 2 for x in range(1, 6)]
evens = [x for x in range(10) if x % 2 == 0]
labels = ["짝" if x % 2 == 0 else "홀" for x in range(5)]
~~~

형식은 [표현식 for 변수 in 반복가능한값 if 조건]이다. if-else는 각 항목의 값을 선택하고, 뒤쪽 if는 포함할 항목을 필터링한다.

### 튜플과 zip

- 튜플은 순서·중복을 허용하지만 튜플 항목을 바꿀 수 없다. 인덱싱·슬라이싱·반복은 가능하며 count(), index()를 제공한다.
- 요소가 하나인 튜플은 쉼표가 필요하다: (1,). 괄호만으로는 튜플이 아니다.
- 튜플 안에 리스트가 있으면 그 리스트의 내용은 바꿀 수 있다.
- 여러 값을 반환하면 튜플로 묶인다. 언패킹과 값 맞바꾸기에 자주 쓴다.
- (표현식 for x in 값)은 튜플이 아니라 제너레이터 표현식이다. 튜플을 만들려면 tuple(표현식 for x in 값)을 쓴다. 제너레이터는 한 번 순회하면 소진된다.
- zip(a, b)는 같은 위치의 값을 튜플로 묶어 내놓는 반복자다. 확인할 때 list(zip(a, b))를 쓴다. 기본적으로 더 짧은 입력에서 끝난다.

### 딕셔너리

- 키:값 쌍을 저장하고 키로 조회한다. 인덱싱·슬라이싱은 하지 않는다.
- 키는 중복 불가, 값은 중복 가능하다. 기존 키에 대입하면 값이 갱신된다.
- 키는 해시 가능해야 한다. 숫자·문자열·불리언·조건을 만족하는 튜플은 가능하고, 리스트·딕셔너리·집합은 불가능하다.

~~~python
student = {"name": "민수", "score": 90}
student["score"] = 95
student["class"] = 2
score = student.get("score", 0)

for key, value in student.items():
    print(key, value)
~~~

- d[key]는 키가 없으면 KeyError가 난다. get(key, 기본값)은 키가 없을 때 기본값을 반환한다.
- for key in d는 키 순회, d.values()는 값, d.items()는 키와 값 쌍 순회다.
- key in d는 키를 확인한다. 값 확인은 value in d.values()를 쓴다.
- 주요 메소드: get(), keys(), values(), items(), update(), pop(), clear(), copy().
- 컴프리헨션: squares = {x: x ** 2 for x in range(1, 6)}
- 값 기준 정렬: sorted(d.items(), key=lambda item: item[1])

### 집합

- 중복을 제거하고 포함 여부나 집합 연산에 쓴다. 순서가 없어 인덱싱할 수 없다.
- 빈 집합은 set()이다. {}는 빈 딕셔너리다.
- add()는 하나 추가, update()는 여러 항목 추가, remove()는 삭제한다. discard()는 없는 값을 지워도 오류가 나지 않는다.

| 연산 | 기호 | 메소드 |
|---|---|---|
| 합집합 | a | b | union() |
| 교집합 | a & b | intersection() |
| 차집합 | a - b | difference() |
| 대칭 차집합 | a ^ b | symmetric_difference() |
| 부분집합 검사 | a <= b | issubset() |
| 상위집합 검사 | a >= b | issuperset() |

리스트 중복 제거에는 set(values)를 활용할 수 있지만 결과 순서는 보장되지 않는다.

---

## 6. 함수 (05_function)

### 정의와 반환

~~~python
def add(a, b):
    return a + b

def add_sub(a, b):
    return a + b, a - b

total, difference = add_sub(5, 3)
~~~

- def로 정의하고 함수 이름에 괄호를 붙여 호출한다.
- 매개변수는 정의에 적는 이름, 인자는 호출 시 전달하는 값이다.
- return은 값을 돌려주고 함수를 끝낸다. return이 없으면 None이다.
- 쉼표로 여러 값을 반환하면 하나의 튜플이 반환된다.

### 기본값, 키워드 인자, 가변 인자

~~~python
def introduce(name, place="안산"):
    return f"{name}은(는) {place}에 삽니다."

introduce("민수")
introduce(place="서울", name="영희")

def total(*args):
    return sum(args)

def profile(**kwargs):
    return kwargs
~~~

- 기본값이 있는 매개변수는 기본값 없는 매개변수 뒤에 둔다.
- 위치 인자는 순서대로, 키워드 인자는 이름으로 전달한다. 위치 인자를 먼저 쓴다.
- *args는 여러 위치 인자를 튜플로 모으고, **kwargs는 키워드 인자를 딕셔너리로 모은다.
- 호출 시 리스트·튜플은 *values, 딕셔너리는 **data로 풀어서 전달할 수 있다.
- 일반적인 선언 순서: def f(일반인자, 기본값인자, *args, **kwargs)

### 변수 범위와 객체 전달

- 함수 안에서 만든 변수는 지역 변수다. 전역 변수에 함수 안에서 다시 대입하려면 global 선언이 필요하다.
- 파이썬은 객체 참조를 함수에 전달한다. 함수 안에서 리스트 내용을 수정하면 호출자도 변경을 본다. 매개변수에 새 객체를 재대입하는 것은 호출자의 변수에 영향을 주지 않는다.
- 정수·문자열·튜플 같은 불변 객체는 함수 안에서 원본 내용을 수정할 수 없다.

### 재귀와 람다

- 재귀 함수는 자기 자신을 호출한다. 반드시 종료 조건(기저 조건)이 있어야 한다.
- 람다는 짧은 표현식으로 만든 이름 없는 함수다.

~~~python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

ordered = sorted(students, key=lambda s: s["score"])
~~~

재귀 문제는 종료 조건과 재귀 호출 입력이 어떻게 작아지는지 확인한다.

---

## 7. 모듈과 패키지 (06_module)

- 모듈은 함수·클래스·변수 등을 담은 파이썬 파일이다. 패키지는 관련 모듈을 디렉터리로 묶은 것이다.
- 표준 라이브러리는 파이썬에 포함된다. 써드파티 패키지는 보통 pip로 설치한다.

~~~python
import math
import math as m
from math import pi, sqrt
~~~

- import 모듈은 모듈 이름을 통해 접근한다. from ... import ...는 가져온 이름을 직접 사용한다.
- 모듈을 import하면 최상위 코드가 실행될 수 있으므로, 실행 코드는 함수 안이나 아래 가드 안에 둔다.

~~~python
if __name__ == "__main__":
    main()
~~~

- 파일을 직접 실행할 때 __name__은 "__main__"이고, import될 때는 모듈 이름이다.
- 패키지 안 모듈: from 패키지명 import 모듈명 또는 from 패키지명.모듈명 import 함수명.
- __init__.py에서 이름을 재노출(re-export)하면 패키지 바깥에서 짧은 경로로 가져올 수 있다.
- import된 바이트코드 캐시는 보통 __pycache__에 생긴다.

---

## 8. 클래스와 객체지향 (07_class)

### 클래스와 객체

- 클래스는 객체를 만들기 위한 설계도이고, 객체는 클래스로 만든 실체다. 클래스의 객체를 인스턴스라고도 한다.
- 속성은 객체가 가진 데이터, 메소드는 객체의 기능이다.
- 객체지향은 관련 데이터와 기능을 객체로 묶어 관리한다.

### 생성자와 변수 종류

~~~python
class Dog:
    species = "강아지"  # 클래스 변수

    def __init__(self, name, age=1):
        self.name = name        # 인스턴스 변수
        self.age = age

    def bark(self):
        print(f"{self.name}: 멍멍")
~~~

- __init__은 객체 생성 시 자동 호출되어 초기 속성을 설정한다.
- self는 현재 메소드를 호출한 객체 자신을 가리키는 첫 매개변수다. 호출할 때 직접 전달하지 않는다.
- 인스턴스 변수(self.name)는 객체마다 다르다. 클래스 변수는 클래스에 소속되어 인스턴스가 공유한다.
- 클래스 변수 변경은 Dog.species처럼 클래스 이름으로 하는 것이 명확하다. 객체에 같은 이름으로 대입하면 인스턴스 변수가 생길 수 있다.
- @classmethod의 첫 매개변수 cls는 클래스 자체를 가리킨다.

### 상속, super(), 오버라이딩

~~~python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("...")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        print(f"{self.name}: 멍멍")
~~~

- 상속은 공통 속성과 메소드를 부모 클래스에 두고 자식이 이어받는 방식이다.
- 자식이 __init__을 정의하면 부모 생성자는 자동 호출되지 않는다. super().__init__(...)으로 호출한다.
- 오버라이딩은 자식이 부모 메소드를 같은 이름으로 다시 정의하는 것이다. 부모 동작도 필요하면 super().메소드명()을 쓴다.
- isinstance(obj, Class)는 해당 클래스/하위 클래스의 인스턴스인지 확인한다. issubclass(Child, Parent)는 상속 관계를 확인한다.

### 다형성과 덕 타이핑

- 다형성은 같은 메소드 호출이 객체에 따라 다르게 동작하는 성질이다. 상속과 오버라이딩으로 구현할 수 있다.
- 파이썬은 필요한 메소드가 있으면 그 객체를 사용할 수 있는 덕 타이핑도 지원한다. 필요한 메소드가 없으면 실행 중 오류가 난다.
- 공통 메소드를 반복문에서 호출하면 새로운 객체 종류를 추가하기 쉽다.

---

## 9. 예외 처리 (08_exception)

- SyntaxError는 코드 규칙을 어겨 실행 전에 발견되는 문법 오류다.
- 예외는 실행 중 발생한다. 예: ZeroDivisionError, IndexError, ValueError, KeyError, TypeError, FileNotFoundError.

~~~python
try:
    number = int(input("숫자: "))
    result = 10 / number
except ValueError as e:
    print("정수를 입력하세요.", e)
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다.")
else:
    print(result)
finally:
    print("항상 실행")
~~~

- try에서 예외가 나면 남은 try 코드를 건너뛰고 일치하는 except로 간다.
- else는 예외가 없을 때만 실행된다. finally는 예외 유무와 관계없이 실행된다.
- 구체적인 예외를 지정하면 예상치 못한 오류를 숨기지 않는다.
- 예외 객체와 메시지는 except 예외종류 as e: 형태로 확인한다.
- raise 예외종류("메시지")로 예외를 직접 발생시킨다. 처리한 예외를 다시 전달할 때는 raise를 쓴다.

---

## 10. 파일과 JSON (09_file)

### 파일 경로와 모드

~~~python
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(base_dir, "test.txt")

with open(path, "r", encoding="utf-8") as f:
    content = f.read()
~~~

- os.path.join()은 경로를 운영체제에 맞게 연결한다.
- __file__로 현재 파이썬 파일의 위치를 알 수 있다.
- 한글 파일은 encoding="utf-8"을 지정한다. with 블록을 벗어나면 파일이 자동으로 닫힌다.

| 모드 | 의미 | 기존 파일 |
|---|---|---|
| r | 읽기 | 읽기, 파일이 없으면 FileNotFoundError |
| w | 쓰기 | 내용 삭제 후 새로 작성 |
| a | 이어 쓰기 | 기존 내용 뒤에 추가 |

- write()는 줄바꿈을 자동으로 넣지 않는다. 필요하면 \n을 직접 쓴다.
- read()는 전체를 문자열로 읽는다. readlines()는 줄 목록으로 읽는다. for line in f는 한 줄씩 읽는다.
- 줄 끝 개행 제거: line.strip() 또는 line.rstrip("\n").
- 없는 파일을 r 모드로 열 수 있으면 FileNotFoundError를 처리한다.

### JSON

- JSON은 데이터 교환 형식이다. 객체는 중괄호와 키:값, 배열은 대괄호로 표현한다.
- 키와 문자열은 큰따옴표, 마지막 항목 뒤 콤마 없음, 주석 불가.
- 대응 관계: 파이썬 dict ↔ JSON object, list ↔ array, True/False ↔ true/false, None ↔ null.

| 변환 | 문자열 | 파일 |
|---|---|---|
| 파이썬 객체 → JSON | json.dumps(obj) | json.dump(obj, f) |
| JSON → 파이썬 객체 | json.loads(text) | json.load(f) |

~~~python
import json

data = {"name": "뽀로로", "scores": [100, 90]}
text = json.dumps(data, ensure_ascii=False, indent=4)
restored = json.loads(text)

with open("score.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

with open("score.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
~~~

- ensure_ascii=False는 한글을 유니코드 이스케이프 대신 그대로 저장·출력한다.
- indent=4는 사람이 읽기 좋게 들여쓴다.
- 이름 끝의 s를 기억한다: dumps/loads는 문자열, dump/load는 파일 객체.

---

## 시험 직전 핵심 비교

| 헷갈리는 개념 | 기억할 점 |
|---|---|
| input() | 항상 문자열이므로 숫자는 int()/float() 변환 |
| / 와 // | /는 나눗셈, //는 몫 |
| == 와 is | 값 비교와 객체 동일성 비교 |
| 문자열과 리스트 | 문자열은 불변, 리스트는 변경 가능 |
| append와 extend | append는 한 항목, extend는 요소들을 펼쳐 추가 |
| sort와 sorted | sort는 원본 변경, sorted는 새 리스트 |
| 튜플 하나짜리 | (값,)처럼 쉼표 필요 |
| 딕셔너리의 in | 기본적으로 키를 검사 |
| 빈 집합 | set(); {}는 빈 딕셔너리 |
| break와 continue | 반복 종료와 다음 차례로 이동 |
| return과 print | return은 값을 돌려주고 print는 화면에 출력 |
| *args와 **kwargs | 각각 튜플과 딕셔너리로 모음 |
| 클래스/인스턴스 변수 | 클래스 공유 값과 객체별 값 |
| w와 a | w는 덮어쓰기, a는 이어쓰기 |
| dump/dumps, load/loads | 파일은 s 없음, 문자열은 s 있음 |

## 빠른 점검

1. input()의 "12 34"를 두 정수로 나누어 받는 방법은?
2. 리스트에서 마지막 값을 꺼내 삭제하는 메소드는?
3. 딕셔너리에서 없는 키를 기본값과 함께 읽는 메소드는?
4. 한 항목짜리 튜플은 어떻게 쓰는가?
5. 예외가 발생하지 않았을 때만 실행되는 블록은?
6. JSON 문자열을 파이썬 자료형으로 바꾸는 함수는?
7. 파일이 없으면 만들고, 기존 파일이면 뒤에 추가하는 모드는?

정답: 1) a, b = map(int, input().split())  2) pop()  3) get()  4) (값,)  5) else  6) json.loads()  7) a
