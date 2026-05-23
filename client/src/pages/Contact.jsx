import SectionHeader from '../components/SectionHeader';
import ContactForm from '../components/ContactForm';

function Contact() {
  return (
    <section className="space-y-10">
      <SectionHeader title="Contact" subtitle="Let’s build your next cloud platform" />
      <div className="grid gap-8 lg:grid-cols-[0.9fr_1.1fr]">
        <div className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl">
          <p className="text-slate-300 leading-relaxed sm:text-lg">
            I collaborate with engineering teams to define secure AWS infrastructure, scalable deployment patterns, and
            observable operations for modern production systems.
          </p>
          <div className="mt-8 space-y-4 text-slate-200">
            <p className="text-sm uppercase tracking-[0.35em] text-cyan-300/80">Reach out</p>
            <p>Email: hello@pranjal.dev</p>
            <p>LinkedIn: /pranjal-bagade</p>
          </div>
        </div>
        <ContactForm />
      </div>
    </section>
  );
}

export default Contact;
