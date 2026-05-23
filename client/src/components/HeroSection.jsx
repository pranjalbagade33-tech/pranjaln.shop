import { motion } from 'framer-motion';

function HeroSection() {
  return (
    <section className="relative overflow-hidden rounded-[2rem] border border-white/10 bg-gradient-to-br from-slate-950/90 via-slate-900/80 to-slate-950/70 p-8 shadow-glow backdrop-blur-xl sm:p-12">
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_top,_rgba(99,102,241,0.22),_transparent_35%)] opacity-80" />
      <div className="relative grid gap-8 lg:grid-cols-[1.2fr_0.8fr] lg:items-center">
        <div className="space-y-6">
          <span className="inline-flex rounded-full border border-cyan-300/20 bg-cyan-300/10 px-4 py-2 text-sm font-semibold tracking-[0.3em] text-cyan-100/90">
            AWS & DevOps Engineer
          </span>
          <h1 className="text-4xl font-black leading-tight text-white sm:text-5xl">
            I build cinematic, cloud-first infrastructure and developer platforms.
          </h1>
          <p className="max-w-xl text-slate-300 sm:text-lg">
            Modernizing application delivery with AWS architecture, infrastructure-as-code, secure automation, and observability systems that scale.
          </p>
          <div className="flex flex-col gap-4 sm:flex-row">
            <a
              href="/projects"
              className="inline-flex items-center justify-center rounded-full bg-gradient-to-r from-violet-500 to-cyan-400 px-6 py-3 text-sm font-semibold text-slate-950 transition hover:scale-[1.01]"
            >
              Explore Projects
            </a>
            <a
              href="/contact"
              className="inline-flex items-center justify-center rounded-full border border-white/10 bg-slate-900/70 px-6 py-3 text-sm font-semibold text-slate-100 transition hover:border-cyan-400/50"
            >
              Connect with me
            </a>
          </div>
        </div>

        <motion.div
          initial={{ opacity: 0, scale: 0.96 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.8, ease: 'easeOut' }}
          className="relative rounded-[2rem] border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur-xl"
        >
          <div className="space-y-5">
            <div className="rounded-3xl border border-violet-400/20 bg-slate-950/80 p-6">
              <p className="text-sm uppercase tracking-[0.35em] text-slate-400">Featured Capability</p>
              <h2 className="mt-4 text-2xl font-semibold text-white">Cloud Architecture Design</h2>
              <p className="mt-3 text-slate-300">Secure, observable, and cost-optimized multi-tier AWS systems with IaC and CI/CD for production scale.</p>
            </div>
            <div className="grid gap-4 sm:grid-cols-2">
              {['Infrastructure as Code', 'Monitoring & Logging', 'Security', 'Service Networking'].map((item) => (
                <div key={item} className="rounded-3xl border border-white/10 bg-slate-950/70 p-4 text-sm text-slate-200">
                  {item}
                </div>
              ))}
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}

export default HeroSection;
