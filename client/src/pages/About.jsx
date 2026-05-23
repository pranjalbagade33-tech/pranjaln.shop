import SectionHeader from '../components/SectionHeader';

function About() {
  return (
    <section className="space-y-10">
      <SectionHeader title="About Me" subtitle="Cloud engineering with a futuristic edge" />
      <div className="grid gap-8 lg:grid-cols-2">
        <div className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
          <p className="text-slate-300 leading-relaxed sm:text-lg">
            I am a cloud and DevOps engineer who builds secure, scalable AWS platforms with infrastructure as code,
            automated pipelines, and end-to-end observability. My portfolio brings together database, networking,
            security, and hosting engineering in a unified, production-ready system design.
          </p>
          <div className="mt-8 space-y-4 text-sm text-slate-300">
            <p><span className="font-semibold text-white">Specialties:</span> Terraform, AWS CDK, Kubernetes, CloudWatch, Prometheus, Vault.</p>
            <p><span className="font-semibold text-white">Approach:</span> design first, automate everything, measure continuously, and secure by default.</p>
          </div>
        </div>
        <div className="grid gap-4">
          {[
            { label: 'Cloud architecture', value: 'Multi-account, service mesh, and hybrid edge integration.' },
            { label: 'Infrastructure automation', value: 'Reusable modules, policy-as-code, and deployment lifecycle management.' },
            { label: 'Security & IAM', value: 'Role-based access, secrets protection, and audit-ready policy enforcement.' },
          ].map((item) => (
            <div key={item.label} className="rounded-[2rem] border border-white/10 bg-slate-900/80 p-6 shadow-glow backdrop-blur-xl">
              <p className="text-sm uppercase tracking-[0.35em] text-cyan-300/80">{item.label}</p>
              <p className="mt-3 text-slate-200">{item.value}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default About;
