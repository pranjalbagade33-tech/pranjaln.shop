import SectionHeader from '../components/SectionHeader';

function Experience() {
  const timeline = [
    {
      title: 'Cloud Platform Architect',
      company: 'AWS-focused engineering teams',
      period: '2024 - Present',
      details: 'Delivered multi-account AWS landing zones, centralized observability, and secure CI/CD workflows for production services.',
    },
    {
      title: 'Infrastructure Automation Lead',
      company: 'DevOps transformation programs',
      period: '2022 - 2024',
      details: 'Built reusable Terraform modules, GitOps pipelines, and policy enforcement for secure deployment automation.',
    },
    {
      title: 'Monitoring & Security Engineer',
      company: 'Platform reliability initiatives',
      period: '2020 - 2022',
      details: 'Implemented centralized logging, alerting, secrets management, and IAM controls across cloud workloads.',
    },
  ];

  return (
    <section className="space-y-10">
      <SectionHeader title="Experience" subtitle="Engineering timeline" />
      <div className="space-y-6">
        {timeline.map((item) => (
          <div key={item.title} className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
            <div className="flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
              <div>
                <h3 className="text-2xl font-semibold text-white">{item.title}</h3>
                <p className="text-sm text-cyan-300/90">{item.company}</p>
              </div>
              <span className="rounded-full bg-cyan-400/10 px-4 py-2 text-sm text-cyan-200">{item.period}</span>
            </div>
            <p className="mt-4 text-slate-300">{item.details}</p>
          </div>
        ))}
      </div>
    </section>
  );
}

export default Experience;
