import { useEffect, useMemo, useState } from 'react';
import SectionHeader from '../components/SectionHeader';
import ProjectCard from '../components/ProjectCard';
import { fetchProjects } from '../services/api';

const categories = [
  'Database',
  'IAC and Automation',
  'Monitoring & Logging',
  'Networking',
  'Security & IAM',
  'Web Hosting',
  'Cloud Architecture',
];

function Projects() {
  const [projects, setProjects] = useState([]);
  const [activeCategory, setActiveCategory] = useState('Cloud Architecture');

  useEffect(() => {
    fetchProjects().then(setProjects);
  }, []);

  const filtered = useMemo(
    () => projects.filter((project) => project.category === activeCategory),
    [projects, activeCategory]
  );

  return (
    <section className="space-y-10">
      <SectionHeader title="Projects" subtitle="Infrastructure and cloud engineering" />
      <div className="grid gap-6 lg:grid-cols-[0.9fr_1.1fr]">
        <aside className="space-y-4 rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
          <p className="text-sm uppercase tracking-[0.35em] text-cyan-300/80">Project categories</p>
          <div className="grid gap-3">
            {categories.map((category) => (
              <button
                key={category}
                onClick={() => setActiveCategory(category)}
                className={`w-full rounded-3xl border px-4 py-3 text-left text-sm transition ${
                  activeCategory === category
                    ? 'border-cyan-400/70 bg-cyan-400/10 text-cyan-100 shadow-glow'
                    : 'border-white/10 bg-slate-900/80 text-slate-300 hover:border-cyan-400/20'
                }`}
              >
                {category}
              </button>
            ))}
          </div>
        </aside>
        <div className="grid gap-6">
          {filtered.length === 0 ? (
            <div className="rounded-[2rem] border border-white/10 bg-slate-900/80 p-8 text-slate-300 shadow-glow backdrop-blur-xl">
              No projects available in this category yet. Explore other cloud engineering areas.
            </div>
          ) : (
            filtered.map((project) => <ProjectCard key={project.slug} project={project} />)
          )}
        </div>
      </div>
    </section>
  );
}

export default Projects;
