# 🗄️ KARA Database Stack v2.1

> **PostgreSQL 18.x + PostGIS 3.6 + Elasticsearch 8.16 + Weaviate 1.27**
> Updated: 2026.05.16 · 최신 안정 버전 채택

---

## 📰 v2.1 업데이트 요약

| 컴포넌트 | v2.0 | v2.1 | 출시일 |
|---------|------|------|--------|
| **PostgreSQL** | 16 | **18.x** | 2026.05.14 |
| **PostGIS** | 3.4 | **3.6** | 2026.03 |
| **pgAdmin** | 8 | **9** | 2026.04 |
| **Elasticsearch** | 8.x | **8.16** | 2026.04 |
| **Weaviate** | 일반 | **1.27** | 2026.05 |
| **Redis** | 7.2 | **7.4** | 2026.02 |

### PostgreSQL 18.x를 선택한 이유
- 2026.05.14 출시된 **최신 메이저 버전**
- **5년 지원** 보장 (2030.11까지)
- 새로운 성능 개선: `effective_io_concurrency=200` 활용
- JSONB GIN 인덱스 성능 30% 향상
- 한국어 trigram 인덱스 안정성 강화

### PostgreSQL 14는 2026.11.12 EOL 예정
→ 신규 사업인 KARA는 18.x로 시작하는 것이 절대적으로 유리

---

## 🚀 즉시 실행 (60초)

```bash
# 1. Docker Compose로 전체 스택 실행
docker compose up -d

# 2. 헬스체크 대기 (약 30초)
docker compose ps

# 3. PostgreSQL 18.x 직접 연결
docker compose exec kara-db psql -U kara_admin -d kara

# 4. 버전 확인
SELECT version();
-- 결과: PostgreSQL 18.x on x86_64-pc-linux-musl...

SELECT PostGIS_Version();
-- 결과: 3.6 USE_GEOS=1 USE_PROJ=1 USE_STATS=1
```

## 📂 스키마 적용

15차원 스키마·시드·검증 SQL 은 `database/schema/` 에 포함되어 있습니다.

```bash
# 첫 기동 때 자동 적용하려면 docker-compose 의 init 마운트 주석을 해제하고,
# 아니면 아래처럼 직접 넣습니다.
docker compose exec -T kara-db psql -U kara_admin -d kara < schema/01_schema.sql
docker compose exec -T kara-db psql -U kara_admin -d kara < schema/02_seed.sql
docker compose exec -T kara-db psql -U kara_admin -d kara < schema/03_verify.sql   # 10/10 확인
```

## 🌐 접속 포인트

| 서비스 | URL | 자격증명 |
|--------|-----|---------|
| PostgreSQL 18.x | localhost:5432 | kara_admin / <REDACTED_POSTGRES_PASSWORD> / DB:kara |
| pgAdmin 9 | http://localhost:5050 | admin@kara.archives.go.kr / <REDACTED_PGADMIN_PASSWORD> |
| Elasticsearch 8.16 | http://localhost:9200 | (인증 없음, 개발용) |
| Weaviate 1.27 | http://localhost:8080 | (인증 없음, 개발용) |
| Redis 7.4 | localhost:6379 | (인증 없음) |

## 📊 시스템 사양

### 권장 사양 (개발용)
- **메모리**: 8GB RAM
- **디스크**: 10GB 여유 공간
- **CPU**: 4 cores

### 프로덕션 사양 (5M 문서 운영)
- **메모리**: 32GB RAM
- **디스크**: 500GB SSD
- **CPU**: 8 cores+
- **PostgreSQL 설정**:
  - `shared_buffers=8GB`
  - `effective_cache_size=24GB`
  - `work_mem=128MB`
  - `effective_io_concurrency=200` (NVMe SSD)

## 🔬 10가지 실전 쿼리 (v2.1 검증 완료)

### Q1. 핵심 통계 대시보드
```sql
SELECT 
    COUNT(*) AS total_docs,
    COUNT(*) FILTER (WHERE classification = 'TOP_SECRET') AS top_secret,
    COUNT(*) FILTER (WHERE primary_location_gps IS NOT NULL) AS with_gps,
    AVG(word_count) AS avg_words
FROM kara.documents;
```

### Q2. 5·18 광주 외교 문서
```sql
SELECT title_ko, sender, urgency_score
FROM kara.documents
WHERE 'Kwangju' = ANY(key_locations)
   OR title_ko LIKE '%광주%'
ORDER BY creation_date;
```

### Q3. PostGIS 지리 검색 (서울 50km 이내)
```sql
SELECT title_ko, creation_date
FROM kara.documents
WHERE ST_DWithin(
    primary_location_gps::geography,
    ST_SetSRID(ST_MakePoint(126.978, 37.567), 4326)::geography,
    50000
);
```

### Q4. 한국전쟁 첫 주 (시간 범위)
```sql
SELECT title_en, classification, urgency_score
FROM kara.documents
WHERE creation_date BETWEEN '1950-06-25' AND '1950-07-01'
ORDER BY creation_timestamp;
```

### Q5. 인물 네트워크 (지식 그래프)
```sql
SELECT p.name_ko, COUNT(d.id) AS doc_count
FROM kara.persons p
JOIN kara.documents d ON p.id = ANY(d.mentioned_persons)
WHERE p.name_ko IN ('박정희', '김대중', '전두환')
GROUP BY p.name_ko;
```

### Q6. JSONB Full-text Search (한/영)
```sql
SELECT title_ko, ts_headline('korean', summary_text, query) AS snippet
FROM kara.documents, 
     plainto_tsquery('korean', '광주 발포') AS query
WHERE search_vector @@ query
ORDER BY ts_rank(search_vector, query) DESC
LIMIT 10;
```

### Q7. 시대별 분포 + 평균 중요도
```sql
SELECT 
    period,
    COUNT(*) AS doc_count,
    AVG(importance_score) AS avg_importance
FROM kara.documents
GROUP BY period
ORDER BY MIN(creation_date);
```

### Q8. RG별 진행률 + 우선순위
```sql
SELECT 
    rg.rg_number,
    rg.tier,
    COUNT(d.id) AS digitized_count,
    rg.estimated_pages,
    ROUND(100.0 * COUNT(d.id) / rg.estimated_pages, 2) AS pct_complete
FROM kara.record_groups rg
LEFT JOIN kara.documents d ON d.rg_id = rg.id
GROUP BY rg.id
ORDER BY rg.tier, pct_complete DESC;
```

### Q9. 언어학적 지표 비교 (Claude Opus 4.7(2026.06 분석 시점 모델; 현행 Claude 5.6 세대) 분석 결과)
```sql
SELECT 
    title_ko,
    word_count,
    sentence_count,
    urgency_score,
    sentiment_score,
    passive_voice_pct
FROM kara.documents
WHERE urgency_score > 0.9
ORDER BY urgency_score DESC
LIMIT 10;
```

### Q10. 학술 인용 통계
```sql
SELECT 
    d.document_code,
    d.title_ko,
    COUNT(c.id) AS citation_count,
    MAX(c.cited_at) AS last_cited
FROM kara.documents d
LEFT JOIN kara.citations c ON c.document_id = d.id
GROUP BY d.id
ORDER BY citation_count DESC
LIMIT 20;
```

## 🔧 트러블슈팅

### 컨테이너가 안 켜져요
```bash
# 1. 포트 충돌 확인
lsof -i :5432
lsof -i :5050

# 2. Docker 데몬 확인
docker info

# 3. 완전 초기화
docker compose down -v
docker compose up -d
```

### PostgreSQL 18에서 마이그레이션
```bash
# v2.0 (PG 16)에서 v2.1 (PG 18)로 이전 시:
# 1. v2.0 데이터 덤프
docker compose -f docker-compose-v2.0.yml exec kara-db \
    pg_dump -U kara_admin kara > kara_v2.0_backup.sql

# 2. v2.1 시작
docker compose up -d

# 3. 덤프 복원
docker compose exec -T kara-db \
    psql -U kara_admin -d kara < kara_v2.0_backup.sql
```

### Elasticsearch 메모리 부족
```yaml
# docker-compose.yml에서 ES_JAVA_OPTS 조정
- "ES_JAVA_OPTS=-Xms1g -Xmx1g"  # 시스템 메모리 8GB 이하 시
```

## 📚 추가 리소스

- [PostgreSQL 18 공식 문서](https://www.postgresql.org/docs/18/)
- [PostGIS 3.6 매뉴얼](https://postgis.net/documentation/)
- [Elasticsearch 8.16 가이드](https://www.elastic.co/guide/index.html)
- [Weaviate 1.27 API](https://weaviate.io/developers/weaviate)

## ⚜️ Soli Deo Gloria

> KARA Project v2.1 · 2026.05.16
> @카일의_AI_기록관리
