import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';

function ProjectCard({ project }) {
  return (
    <motion.article
      whileHover={{ y: -6 }}
      transition={{ duration: 0.3, ease: 'easeOut' }}
      className="group overflow-hidden rounded-[2rem] border border-white/10 bg-slate-950/70 p-6 shadow-glow backdrop-blur-xl"
    >
      <div className="mb-4 flex items-center justify-between gap-4">
        <span className="rounded-full bg-cyan-400/10 px-3 py-1 text-xs font-semibold uppercase tracking-[0.35em] text-cyan-300">
          {project.category}
        </span>
        <div className="text-right text-xs text-slate-400">
          AWS • {project.aws_services?.join(', ')?.slice(0, 40)}...
        </div>
      </div>
      <div className="space-y-3">
        <h3 className="text-xl font-semibold text-white">{project.title}</h3>
        <p className="text-sm leading-6 text-slate-300 line-clamp-3">{project.summary}</p>
      </div>
      <div className="mt-6 flex flex-wrap items-center gap-3">
        <Link
          to={`/projects/${project.slug}`}
          className="rounded-full bg-violet-500/20 px-4 py-2 text-sm font-semibold text-violet-200 transition hover:bg-violet-500/30"
        >
          View details
        </Link>
        <a
          href={project.github_link}
          target="_blank"
          rel="noreferrer"
          className="rounded-full border border-white/10 px-4 py-2 text-sm text-slate-300 transition hover:border-cyan-400/50"
        >
          GitHub
        </a>
        <a
          href={project.live_link}
          target="_blank"
          rel="noreferrer"
          className="rounded-full border border-white/10 px-4 py-2 text-sm text-slate-300 transition hover:border-violet-400/50"
        >
          Live preview
        </a>
      </div>
    </motion.article>
  );
}

export default ProjectCard;
