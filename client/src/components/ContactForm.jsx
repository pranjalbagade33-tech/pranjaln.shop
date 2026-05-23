import { useState } from 'react';
import { submitContactForm } from '../services/api';

function ContactForm() {
  const [form, setForm] = useState({ name: '', email: '', message: '' });
  const [status, setStatus] = useState(null);

  const handleSubmit = async (event) => {
    event.preventDefault();
    setStatus('sending');
    try {
      await submitContactForm(form);
      setStatus('success');
      setForm({ name: '', email: '', message: '' });
    } catch (error) {
      setStatus('error');
    }
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="grid gap-5 rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-glow backdrop-blur-xl"
    >
      <div className="space-y-2">
        <label className="text-sm font-medium text-slate-200">Name</label>
        <input
          value={form.name}
          onChange={(event) => setForm({ ...form, name: event.target.value })}
          type="text"
          required
          className="w-full rounded-3xl border border-white/10 bg-slate-900/80 px-4 py-3 text-sm text-slate-100 outline-none transition focus:border-cyan-400/80"
          placeholder="Pranjal Bagade"
        />
      </div>
      <div className="space-y-2">
        <label className="text-sm font-medium text-slate-200">Email</label>
        <input
          value={form.email}
          onChange={(event) => setForm({ ...form, email: event.target.value })}
          type="email"
          required
          className="w-full rounded-3xl border border-white/10 bg-slate-900/80 px-4 py-3 text-sm text-slate-100 outline-none transition focus:border-cyan-400/80"
          placeholder="hello@pranjal.dev"
        />
      </div>
      <div className="space-y-2">
        <label className="text-sm font-medium text-slate-200">Message</label>
        <textarea
          value={form.message}
          onChange={(event) => setForm({ ...form, message: event.target.value })}
          rows="5"
          required
          className="w-full rounded-3xl border border-white/10 bg-slate-900/80 px-4 py-3 text-sm text-slate-100 outline-none transition focus:border-cyan-400/80"
          placeholder="Describe your cloud automation goal..."
        />
      </div>
      <button
        type="submit"
        className="inline-flex items-center justify-center rounded-full bg-gradient-to-r from-cyan-400 to-violet-500 px-6 py-3 text-sm font-semibold text-slate-950 transition hover:scale-[1.01]"
      >
        {status === 'sending' ? 'Sending...' : 'Send message'}
      </button>
      {status === 'success' && <p className="text-sm text-emerald-300">Message sent successfully.</p>}
      {status === 'error' && <p className="text-sm text-rose-300">Unable to send message. Try again later.</p>}
    </form>
  );
}

export default ContactForm;
