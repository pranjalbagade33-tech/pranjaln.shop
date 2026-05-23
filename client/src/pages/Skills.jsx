import { useEffect, useState } from 'react';
import SectionHeader from '../components/SectionHeader';
import SkillChip from '../components/SkillChip';
import { fetchSkills } from '../services/api';

function Skills() {
  const [skills, setSkills] = useState([]);

  useEffect(() => {
    fetchSkills().then(setSkills);
  }, []);

  return (
    <section className="space-y-10">
      <SectionHeader title="Skills" subtitle="Technical pillars" />
      <div className="grid gap-6 lg:grid-cols-2">
        <div className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
          <h3 className="text-2xl font-semibold text-white">Platform engineering strengths</h3>
          <p className="mt-4 text-slate-300 leading-relaxed">
            I combine cloud-native services, infrastructure-as-code, and operational tooling to deliver modern
            infrastructure platforms that are secure, resilient, and observable.
          </p>
        </div>
        <div className="grid gap-4">
          {skills.map((skill) => (
            <div key={skill.id} className="rounded-[2rem] border border-white/10 bg-slate-900/80 p-6 shadow-glow backdrop-blur-xl">
              <div className="flex items-center justify-between gap-3">
                <div>
                  <p className="text-xl font-semibold text-white">{skill.title}</p>
                  <p className="mt-2 text-sm text-slate-400">{skill.category}</p>
                </div>
                <SkillChip label={skill.level} />
              </div>
              <p className="mt-4 text-slate-300">{skill.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Skills;
