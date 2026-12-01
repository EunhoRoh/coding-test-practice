# SQL 1. 대전 회원 목록

주제: SELECT · WHERE · ORDER BY

city가 대전인 회원의 member_id, name, joined_at을 조회하세요. 가입일(joined_at)이 빠른 순으로, 가입일이 같으면 member_id가 작은 순으로 정렬합니다.

결과 칸(컬럼): member_id, name, joined_at

SELECT member_id, name, joined_at WHERE city = '대전' ORDER BY joined_at, member_id ASCENDING, ASCENDING

## 테이블

```
stations (대여소): station_id, name, district(구)
members (회원): member_id, name, birth_year, gender('M'/'F'), city, joined_at('YYYY-MM-DD')
bikes (자전거): bike_id, model, bike_type('일반'/'전기'), home_station
rentals (대여): rental_id, member_id, bike_id, start_station, end_station,
               start_time, end_time('YYYY-MM-DD HH:MM:SS'), distance_km, fee(원)
```

## 푸는 법

1. answer.sql에 쿼리를 씁니다. SELECT 한 문장을 쓰고 세미콜론(;)으로 끝냅니다.
2. coding_test_practice 폴더에서 `python run.py sql 1`을 실행해 채점합니다.
