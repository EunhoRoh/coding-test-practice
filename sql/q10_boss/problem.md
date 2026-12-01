# SQL 10. 보스: 다른 구로 넘어간 비율

주제: JOIN 두 번 · 비율 · ROUND

출발 대여소가 있는 구(district)별로, 다른 구에 반납한 대여가 몇 %인지 조회하세요. 비율은 소수 첫째 자리까지 반올림합니다. 결과 칸은 district(출발 구), total(전체 대여 수), moved(다른 구로 간 수), moved_pct(비율)입니다. moved_pct가 큰 순으로, 같으면 district 가나다순으로 정렬합니다.

결과 칸(컬럼): district, total, moved, moved_pct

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
2. coding_test_practice 폴더에서 `python run.py sql 10`을 실행해 채점합니다.
