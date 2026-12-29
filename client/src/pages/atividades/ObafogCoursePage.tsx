import { useState } from "react";
import { LuArrowLeft, LuArrowRight, LuCheck } from "react-icons/lu";
import { Link, useParams } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { useAuth } from "../../context/AuthContext";
import { getObafogCourseBySlug } from "../../data/obafogCourses";

export function ObafogCoursePage() {
  const { courseSlug = "" } = useParams();
  const course = getObafogCourseBySlug(courseSlug);
  const { isKeyChecked, toggleChecklistKey } = useAuth();
  const [activeLessonIndex, setActiveLessonIndex] = useState(0);

  if (!course) {
    return (
      <section className="view active editorial-section">
        <Breadcrumb
          items={[
            { label: "Início", to: "/" },
            { label: "Atividades", to: "/atividades" },
            { label: "OBAFOG", to: "/atividades/astronomia/obafog" },
            { label: "Curso não encontrado" },
          ]}
        />
        <header className="page-intro">
          <h1>Curso da OBAFOG não encontrado</h1>
          <p>Escolha um dos cursos práticos na página da OBAFOG.</p>
        </header>
        <Link to="/atividades/astronomia/obafog" className="btn-gold">
          Ver cursos da OBAFOG
        </Link>
      </section>
    );
  }

  const safeIndex = Math.min(activeLessonIndex, course.lessons.length - 1);
  const activeLesson = course.lessons[safeIndex];
  const lessonKey = `obafog-course:${course.slug}:${activeLesson.id}`;
  const isLessonDone = isKeyChecked(lessonKey);

  const completedCount = course.lessons.filter((l) =>
    isKeyChecked(`obafog-course:${course.slug}:${l.id}`)
  ).length;
  const percent = Math.round((completedCount / course.lessons.length) * 100);

  return (
    <section
      className="view active lxp-course-page"
      aria-labelledby="obafog-course-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Astronomia e Foguetes", to: "/atividades/astronomia" },
          { label: "OBAFOG", to: "/atividades/astronomia/obafog" },
          { label: course.title },
        ]}
      />

      <header className="lxp-course-header">
        <div className="lxp-course-header-copy">
          <h1 id="obafog-course-title">{course.title}</h1>
          <p>{course.overview}</p>
          <div className="course-row-meta tabular-num">
            <span>{course.category}</span>
            <span>{course.levels}</span>
            <span>{course.lessons.length} aulas práticas</span>
          </div>
        </div>
      </header>

      <div className="lxp-course-progress">
        <div className="trilha-progress-label tabular-num">
          <span>
            {completedCount} de {course.lessons.length} aulas concluídas
          </span>
          <strong>{percent}%</strong>
        </div>
        <div
          className="trilha-progress-track"
          role="progressbar"
          aria-valuenow={percent}
          aria-valuemin={0}
          aria-valuemax={100}
        >
          <div className="trilha-progress-fill" style={{ width: `${percent}%` }} />
        </div>
      </div>

      <div className="lxp-course-layout">
        <nav className="lxp-course-modules-nav" aria-label="Aulas do curso">
          <h2 className="lxp-course-nav-title">Aulas</h2>
          <ol className="lxp-module-nav-list">
            {course.lessons.map((lesson, idx) => {
              const done = isKeyChecked(`obafog-course:${course.slug}:${lesson.id}`);
              const isCurrent = idx === safeIndex;

              return (
                <li key={lesson.id}>
                  <button
                    type="button"
                    className={`lxp-module-nav-btn${isCurrent ? " is-active" : ""}${
                      done ? " is-done" : ""
                    }`}
                    onClick={() => setActiveLessonIndex(idx)}
                    aria-current={isCurrent ? "step" : undefined}
                  >
                    <span className="lxp-module-nav-meta tabular-num">
                      <span>Aula {idx + 1}</span>
                      <span>{done ? "Concluída" : `~${lesson.durationMinutes} min`}</span>
                    </span>
                    <strong>{lesson.title}</strong>
                  </button>
                </li>
              );
            })}
          </ol>
        </nav>

        <article className="lxp-course-stage">
          <div className="lxp-stage-head">
            <span className="trilha-module-week tabular-num">
              Aula {safeIndex + 1} de {course.lessons.length} · ~{activeLesson.durationMinutes} min
            </span>
            <h2>{activeLesson.title}</h2>
            <p>{activeLesson.summary}</p>
          </div>

          <ul className="lxp-lesson-points">
            {activeLesson.keyPoints.map((point) => (
              <li key={point}>{point}</li>
            ))}
          </ul>

          <div className="lxp-lesson-tip">
            <strong>Na prática:</strong> {activeLesson.practicalTip}
          </div>

          <div className="lxp-stage-footer">
            <button
              type="button"
              className={isLessonDone ? "btn-outline-light" : "btn-gold"}
              onClick={() => toggleChecklistKey(lessonKey)}
            >
              <LuCheck className="inline-icon" aria-hidden="true" />
              <span>
                {isLessonDone ? "Aula concluída (desmarcar)" : "Marcar aula como concluída"}
              </span>
            </button>

            <div className="lxp-stage-nav-pair">
              <button
                type="button"
                className="btn-outline-light"
                disabled={safeIndex === 0}
                onClick={() => setActiveLessonIndex((i) => Math.max(0, i - 1))}
              >
                <LuArrowLeft className="inline-icon" aria-hidden="true" />
                <span>Anterior</span>
              </button>
              <button
                type="button"
                className="btn-outline-light"
                disabled={safeIndex === course.lessons.length - 1}
                onClick={() =>
                  setActiveLessonIndex((i) =>
                    Math.min(course.lessons.length - 1, i + 1)
                  )
                }
              >
                <span>Próxima aula</span>
                <LuArrowRight className="inline-icon" aria-hidden="true" />
              </button>
            </div>
          </div>
        </article>
      </div>

      <div className="back-wrap left-aligned">
        <Link to="/atividades/astronomia/obafog" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para cursos da OBAFOG</span>
        </Link>
      </div>
    </section>
  );
}
