import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import HeroSection from '../components/HeroSection';
import ProjectCard from '../components/ProjectCard';
import SectionHeader from '../components/SectionHeader';
import ContactForm from '../components/ContactForm';
import { fetchProjects, fetchSkills } from '../services/api';

function Home() {
  const [featuredProjects, setFeaturedProjects] = useState([]);
  const [skills, setSkills] = useState([]);

  useEffect(() => {
    fetchProjects().then((data) => setFeaturedProjects(data.slice(0, 3)));
    fetchSkills().then((data) => setSkills(data.slice(0, 6)));
  }, []);

  return (
    <div className="space-y-12">
      <HeroSection />

      <section className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
        <SectionHeader title="About preview" subtitle="Trusted by cloud-native leaders" />
        <p className="max-w-4xl text-slate-300 sm:text-lg">
          I design resilient, secure, and highly automated cloud architectures for modern enterprises. My work
          combines infrastructure as code, observability, and security automation to deliver reliable pipelines,
          optimized deployment patterns, and operational excellence.
        </p>
        <div className="mt-8 grid gap-4 sm:grid-cols-3">
          {[
            'AWS Cloud Architecture',
            'Terraform & CDK Automation',
            'Monitoring, Logging & Alerting',
          ].map((item) => (
            <div key={item} className="rounded-3xl border border-white/10 bg-slate-900/80 p-6 text-sm text-slate-200">
              {item}
            </div>
          ))}
        </div>
      </section>

      <section className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
        <SectionHeader title="Skills preview" subtitle="Core capabilities" />
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {skills.map((skill) => (
            <div key={skill.id} className="rounded-3xl border border-white/10 bg-slate-900/80 p-5 text-slate-200">
              <p className="text-sm uppercase tracking-[0.35em] text-slate-400">{skill.category}</p>
              <h3 className="mt-3 text-xl font-semibold text-white">{skill.title}</h3>
              <p className="mt-2 text-sm text-slate-300">{skill.level}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
        <div className="flex items-center justify-between gap-4">
          <SectionHeader title="Featured projects" subtitle="Portfolio highlights" />
          <Link
            to="/projects"
            className="rounded-full border border-cyan-400/20 px-4 py-2 text-sm text-cyan-200 transition hover:bg-cyan-400/10"
          >
            View all projects
          </Link>
        </div>
        <div className="grid gap-6 lg:grid-cols-3">
          {featuredProjects.map((project) => (
            <ProjectCard key={project.slug} project={project} />
          ))}
        </div>
      </section>

      <section className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
        <div className="grid gap-8 lg:grid-cols-[0.8fr_1.2fr] lg:items-center">
          <div>
            <SectionHeader title="Contact preview" subtitle="Let's build together" />
            <p className="max-w-xl text-slate-300 sm:text-lg">
              If you want to collaborate on cloud infrastructure, secure automation, or production-grade observability,
              let’s connect and build the next generation of platform engineering solutions.
            </p>
            <Link
              to="/contact"
              className="mt-6 inline-flex rounded-full bg-gradient-to-r from-violet-500 to-cyan-400 px-6 py-3 text-sm font-semibold text-slate-950 transition hover:scale-[1.01]"
            >
              Start the conversation
            </Link>
          </div>
          <div className="rounded-[2rem] border border-white/10 bg-slate-900/80 p-6">
            <p className="text-sm uppercase tracking-[0.35em] text-slate-400">Reach out</p>
            <p className="mt-4 text-slate-200">Email: hello@pranjal.dev</p>
            <p className="mt-2 text-slate-200">Location: Pune, India</p>
            <p className="mt-2 text-slate-200">Availability: Open for senior cloud and DevOps roles</p>
          </div>
        </div>
      </section>

      <ContactForm />
    </div>
  );
}

export default Home;
