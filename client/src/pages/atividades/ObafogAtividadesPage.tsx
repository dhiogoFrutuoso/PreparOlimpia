import { useEffect, useMemo, useState } from "react";
import {
  LuArrowLeft,
  LuArrowRight,
  LuExternalLink,
  LuShieldAlert,
} from "react-icons/lu";
import { Link } from "react-router-dom";
import { ListSearchBar } from "../../components/common/ListSearchBar";
import { LoadMoreFooter } from "../../components/common/LoadMoreFooter";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { useAuth } from "../../context/AuthContext";
import { OBAFOG_COURSES } from "../../data/obafogCourses";
import { matchesSearchTokens, tokenizeSearchQuery } from "../../lib/searchFilter";

const PAGE_STEP = 10;

export function ObafogAtividadesPage() {
  const { isKeyChecked } = useAuth();
  const [searchQuery, setSearchQuery] = useState("");
  const [visibleCount, setVisibleCount] = useState(PAGE_STEP);

  useEffect(() => {
    setVisibleCount(PAGE_STEP);
  }, [searchQuery]);

  const filteredCourses = useMemo(() => {
    const tokens = tokenizeSearchQuery(searchQuery);
    if (tokens.length === 0) return OBAFOG_COURSES;
    return OBAFOG_COURSES.filter((course) =>
      matchesSearchTokens(tokens, [
        course.number,
        course.title,
        course.shortDescription,
        course.overview,
        course.category,
        course.levels,
        ...course.lessons.flatMap((l) => [l.title, l.summary]),
      ])
    );
  }, [searchQuery]);

  const visibleCourses = useMemo(
    () => filteredCourses.slice(0, visibleCount),
    [filteredCourses, visibleCount]
  );

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="obafog-ativ-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Astronomia e Foguetes", to: "/atividades/astronomia" },
          { label: "OBAFOG" },
        ]}
      />

      <header className="page-intro page-intro-split">
        <div>
          <h1 id="obafog-ativ-title">OBAFOG — Cursos Práticos</h1>
          <p>
            Cada tema da Olimpíada Brasileira de Foguetes funciona como um curso
            separado: conduta na prova, segurança obrigatória, estratégia para
            pegar o máximo de pontos e montagem passo a passo de cada modelo.
          </p>
        </div>
        <Link
          to="/olimpiadas/obafog/provas"
          className="btn-outline-light portal-direct-link"
        >
          <span>Regulamentos oficiais</span>
          <LuExternalLink className="inline-icon" aria-hidden="true" />
        </Link>
      </header>

      <div className="obafog-safety-strip" role="note">
        <LuShieldAlert aria-hidden="true" />
        <p>
          <strong>Segurança obrigatória:</strong> todo lançamento de teste ou
          prova deve ocorrer em área aberta, longe de pessoas e fios elétricos,
          sempre com supervisão de um professor ou adulto responsável.
        </p>
      </div>

      <div className="section-block">
        <h2 className="section-heading">Módulos e cursos da OBAFOG</h2>

        <ListSearchBar
          id="obafog-courses-search"
          label="Pesquisar cursos da OBAFOG"
          placeholder="Pesquisar por modelo de foguete, segurança, base, nível ou aula prática..."
          value={searchQuery}
          onChange={setSearchQuery}
          ariaLabel="Pesquisar módulos e cursos da OBAFOG"
        />

        {filteredCourses.length === 0 ? (
          <div className="state-band">
            <h3 className="state-heading">
              Nenhum curso encontrado para &ldquo;{searchQuery}&rdquo;
            </h3>
            <p>Tente outro termo ou limpe a pesquisa para ver todos os módulos.</p>
            <div className="state-actions">
              <button
                type="button"
                className="btn-gold"
                onClick={() => setSearchQuery("")}
              >
                Limpar pesquisa
              </button>
            </div>
          </div>
        ) : (
          <>
            <p className="results-summary tabular-num">
              {filteredCourses.length > visibleCourses.length
                ? `Mostrando ${visibleCourses.length} de ${filteredCourses.length} cursos práticos`
                : `${filteredCourses.length} ${
                    filteredCourses.length === 1 ? "curso prático" : "cursos práticos"
                  }`}
            </p>
            <div className="course-catalog-list">
              {visibleCourses.map((course) => {
                const doneCount = course.lessons.filter((lesson) =>
                  isKeyChecked(`obafog-course:${course.slug}:${lesson.id}`)
                ).length;

                return (
                  <Link
                    key={course.slug}
                    to={`/atividades/astronomia/obafog/${course.slug}`}
                    className="course-catalog-row"
                  >
                    <span className="course-row-num tabular-num" aria-hidden="true">
                      {course.number}
                    </span>

                    <div className="course-row-main">
                      <div className="course-row-head">
                        <h3>{course.title}</h3>
                      </div>
                      <p className="course-row-sub">{course.shortDescription}</p>
                      <div className="course-row-meta tabular-num">
                        <span>{course.category}</span>
                        <span>{course.levels}</span>
                        <span>{course.lessons.length} aulas práticas</span>
                        {doneCount > 0 && (
                          <span>
                            {doneCount}/{course.lessons.length} concluídas
                          </span>
                        )}
                      </div>
                    </div>

                    <span className="course-row-cta">
                      <span>{doneCount > 0 ? "Continuar curso" : "Abrir curso"}</span>
                      <LuArrowRight className="inline-icon" aria-hidden="true" />
                    </span>
                  </Link>
                );
              })}
            </div>

            <LoadMoreFooter
              shownCount={visibleCourses.length}
              totalCount={filteredCourses.length}
              itemLabelSingular="curso prático"
              itemLabelPlural="cursos práticos"
              step={PAGE_STEP}
              onLoadMore={() => setVisibleCount((prev) => prev + PAGE_STEP)}
            />
          </>
        )}
      </div>

      <div className="olympiad-actions-bar">
        <Link to="/olimpiadas/obafog" className="btn-outline-light">
          <span>Guia geral da OBAFOG</span>
        </Link>
        <a
          href="https://site.oba.org.br/regulamento-oba-e-obafog"
          target="_blank"
          rel="noopener noreferrer"
          className="btn-outline-light"
        >
          <span>Portal oficial de regulamentos</span>
          <LuExternalLink className="inline-icon" aria-hidden="true" />
        </a>
        <Link to="/atividades/astronomia" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Astronomia e Foguetes</span>
        </Link>
      </div>
    </section>
  );
}
