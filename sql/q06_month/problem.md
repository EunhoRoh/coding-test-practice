# SQL 6. 월별 대여 수

주제: 날짜 함수

2026년 대여가 월마다 몇 건인지 세세요. 월은 대여 시작 시각(start_time)으로 정합니다. 결과 칸은 month(1~12 정수), rental_count이고, month 순으로 정렬합니다.

결과 칸(컬럼): month, rental_count

## 테이블

```
stations (대여소): station_id, name, district(구)
members (회원): member_id, name, birth_year, gender('M'/'F'), city, joined_at('YYYY-MM-DD')
bikes (자전거): bike_id, model, bike_type('일반'/'전기'), home_station
rentals (대여): rental_id, member_id, bike_id, start_station, end_station,
               start_time, end_time('YYYY-MM-DD HH:MM:SS'), distance_km, fee(원)
```

## 참고

프로그래머스(MySQL)에서는 MONTH(start_time)으로 월을 꺼내고, YEAR(start_time) = 2026으로 연도를 거릅니다. 이 연습 DB는 SQLite라서 strftime('%m', start_time)을 씁니다.

## 푸는 법

1. answer.sql에 쿼리를 씁니다. SELECT 한 문장을 쓰고 세미콜론(;)으로 끝냅니다.
2. coding_test_practice 폴더에서 `python run.py sql 6`을 실행해 채점합니다.
