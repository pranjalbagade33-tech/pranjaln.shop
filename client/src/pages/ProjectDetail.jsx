import { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import SectionHeader from '../components/SectionHeader';
import { fetchProjectDetail } from '../services/api';

function ProjectDetail() {
  const { slug } = useParams();
  const [project, setProject] = useState(null);

  useEffect(() => {
    if (slug) {
      fetchProjectDetail(slug).then(setProject);
    }
  }, [slug]);

  if (!project) {
    return <div className="text-slate-300">Loading project details...</div>;
  }

  return (
    <section className="space-y-10">
      <SectionHeader title={project.title} subtitle={project.category} />
      <div className="grid gap-8 lg:grid-cols-[1.05fr_0.95fr]">
        <div className="space-y-6 rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
          <p className="text-slate-300 leading-relaxed">{project.description}</p>
          <div className="space-y-4">
            <div>
              <p className="text-sm uppercase tracking-[0.35em] text-slate-400">Architecture overview</p>
              <p className="mt-3 text-slate-300">{project.architecture_overview}</p>
            </div>
            <div>
              <p className="text-sm uppercase tracking-[0.35em] text-slate-400">Screenshots</p>
              <div className="mt-4 grid gap-4 sm:grid-cols-2">
                {project.screenshots?.map((screenshot) => (
                  <img key={screenshot} src={screenshot} alt={`${project.title} screenshot`} className="h-44 w-full rounded-3xl object-cover" />
                ))}
              </div>
            </div>
          </div>
        </div>

        <aside className="space-y-6 rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
          <div>
            <p className="text-sm uppercase tracking-[0.35em] text-cyan-300/80">AWS services</p>
            <ul className="mt-4 space-y-3 text-slate-300">
              {project.aws_services?.map((service) => (
                <li key={service} className="rounded-3xl border border-white/10 bg-slate-900/80 px-4 py-3">
                  {service}
                </li>
              ))}
            </ul>
          </div>
          <div className="space-y-4">
            <a
              href={project.github_link}
              target="_blank"
              rel="noreferrer"
              className="block rounded-full bg-violet-500/20 px-5 py-3 text-center text-sm font-semibold text-violet-100 transition hover:bg-violet-500/30"
            >
              Explore on GitHub
            </a>
            <a
              href={project.live_link}
              target="_blank"
              rel="noreferrer"
              className="block rounded-full border border-cyan-400/20 px-5 py-3 text-center text-sm font-semibold text-cyan-100 transition hover:border-cyan-400/50"
            >
              Visit subdomain
            </a>
          </div>
          <Link to="/projects" className="text-sm text-slate-400 underline underline-offset-4 hover:text-white">
            Back to projects
          </Link>
        </aside>
      </div>
    </section>
  );
}

export default ProjectDetail;
