# SQL 7. 거리 구간별 대여

주제: CASE WHEN

거리(distance_km)가 5 미만이면 '짧음', 5 이상 15 미만이면 '보통', 15 이상이면 '장거리'로 나눕니다. 구간(band)별 대여 수(rental_count)를 조회하세요. 순서는 짧음, 보통, 장거리입니다.

결과 칸(컬럼): band, rental_count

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
2. coding_test_practice 폴더에서 `python run.py sql 7`을 실행해 채점합니다.
