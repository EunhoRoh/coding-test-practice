# SQL 4. 모델별 전기자전거 매출

주제: INNER JOIN · SUM

전기자전거(bike_type이 "전기") 대여만 보고, 모델(model)별 대여 횟수(rental_count)와 요금 합계(total_fee)를 조회하세요. 요금 합계가 큰 순으로 정렬합니다.

결과 칸(컬럼): model, rental_count, total_fee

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
2. coding_test_practice 폴더에서 `python run.py sql 4`을 실행해 채점합니다.
