CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(256) NOT NULL,
    description TEXT,
    is_important BOOLEAN NOT NULL DEFAULT FALSE,
    deadline_at DATE NOT NULL,
    quadrant VARCHAR(2) NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT now(),
    completed_at TIMESTAMP WITHOUT TIME ZONE
);

ALTER TABLE tasks ADD COLUMN IF NOT EXISTS deadline_at DATE;
UPDATE tasks
SET deadline_at = CURRENT_DATE + CASE WHEN quadrant IN ('Q1', 'Q3') THEN 2 ELSE 7 END
WHERE deadline_at IS NULL;
ALTER TABLE tasks ALTER COLUMN deadline_at SET NOT NULL;
ALTER TABLE tasks DROP COLUMN IF EXISTS is_urgent;

INSERT INTO tasks (title, description, is_important, deadline_at, quadrant, completed)
SELECT * FROM (VALUES
    ('Сдать проект по FastAPI', 'Завершить разработку API и написать документацию',
     TRUE, CURRENT_DATE + 2, 'Q1', FALSE),
    ('Изучить SQLAlchemy', 'Прочитать документацию и попробовать примеры',
     TRUE, CURRENT_DATE + 7, 'Q2', FALSE),
    ('Сходить на лекцию', NULL,
     FALSE, CURRENT_DATE + 2, 'Q3', FALSE),
    ('Посмотреть сериал', 'Новый сезон любимого сериала',
     FALSE, CURRENT_DATE + 7, 'Q4', TRUE),
    ('Сдать отчёт по практике', 'Загрузить файл до конца дня',
     TRUE, CURRENT_DATE + 2, 'Q1', FALSE),
    ('Подготовиться к экзамену', 'Повторить темы по базам данных',
     TRUE, CURRENT_DATE + 7, 'Q2', FALSE),
    ('Ответить в чате группы', 'Подтвердить время встречи до обеда',
     FALSE, CURRENT_DATE + 2, 'Q3', FALSE),
    ('Посмотреть подборку фильмов', NULL,
     FALSE, CURRENT_DATE + 7, 'Q4', FALSE)
) AS seed
WHERE NOT EXISTS (SELECT 1 FROM tasks);
