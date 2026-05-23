import { useEffect, useState } from 'react';
import SectionHeader from '../components/SectionHeader';
import { fetchCertifications } from '../services/api';

const fallbackCertifications = [
  {
    id: 'oci-25aicfa',
    title: 'OCI Certified Foundations Associate',
    provider: 'Oracle',
    issued_date: '2025',
    details: 'Oracle Cloud Infrastructure fundamentals certification.',
    href: '/assets/OCI25AICFA - oracle.jpeg',
  },
  {
    id: 'intro-cybersecurity-1',
    title: 'Introduction to Cybersecurity',
    provider: 'Simplilearn',
    issued_date: '2025',
    details: 'Cybersecurity fundamentals, threat analysis, and protection techniques.',
    href: '/assets/Introduction_to_Cybersecurity_certificate_pranjalbagade04-gmail-com_3a07d69f-5973-48bc-b05d-79665be6fcc2.pdf',
  },
  {
    id: 'intro-cybersecurity-2',
    title: 'Introduction to Cybersecurity',
    provider: 'Simplilearn',
    issued_date: '2025',
    details: 'Additional cybersecurity certificate asset.',
    href: '/assets/intro to cyber secuirty.pdf',
  },
  {
    id: 'python-software-engineering',
    title: 'Python for Software Engineering',
    provider: 'Python',
    issued_date: '2024',
    details: 'Software engineering with Python, automation, and scripting.',
    href: '/assets/Python for Software Engineering certificate.png',
  },
  {
    id: 'simplilearn-professional',
    title: 'Simplilearn Professional Certificate',
    provider: 'Simplilearn',
    issued_date: '2024',
    details: 'Training in cloud, DevOps, and modern infrastructure automation.',
    href: '/assets/Simplilearn Certificate.pdf',
  },
  {
    id: 'amazon-cloud-prac',
    title: 'Amazon Cloud Practice',
    provider: 'AWS',
    issued_date: '2024',
    details: 'Amazon cloud practice certification asset.',
    href: '/assets/amazon cloud prac.pdf',
  },
  {
    id: 'oracle-ecertificate',
    title: 'Oracle eCertificate',
    provider: 'Oracle',
    issued_date: '2024',
    details: 'Oracle cloud certification eCertificate.',
    href: '/assets/eCertificate - oracle.pdf',
  },
  {
    id: 'oracle-ecertificate-feb',
    title: 'Oracle eCertificate (Feb)',
    provider: 'Oracle',
    issued_date: '2024',
    details: 'Oracle certification issued in February.',
    href: '/assets/eCertificate - orcale 16 feb.pdf',
  },
  {
    id: 'deloitte-certificate',
    title: 'Deloitte Certificate',
    provider: 'Deloitte',
    issued_date: '2024',
    details: 'Deloitte-related certificate asset.',
    href: '/assets/delotiee.pdf',
  },
  {
    id: 'personal-certificate',
    title: 'Personal Certificate',
    provider: 'Portfolio',
    issued_date: '2023',
    details: 'Personal certificate asset from the repository.',
    href: '/assets/Pranjal Bagade certiifcate.pdf',
  },
  {
    id: 'whatsapp-certificate',
    title: 'Certificate Snapshot',
    provider: 'Portfolio',
    issued_date: '2023',
    details: 'Certificate image stored in assets.',
    href: '/assets/WhatsApp Image 2023-01-12 at 8.19.45 PM.jpeg',
  },
  {
    id: 'offer-letter-inamigos',
    title: 'Offer Letter (InAmigos)',
    provider: 'Documents',
    issued_date: '2023',
    details: 'Offer letter stored in assets.',
    href: '/assets/Pranjal Ashok Bagade OFFER LETTER_InAmigos (2).pdf',
  },
  {
    id: 'personal-pdf',
    title: 'Personal Document',
    provider: 'Documents',
    issued_date: '2023',
    details: 'Personal PDF file from assets.',
    href: '/assets/Pranjal Ashok Bagade.pdf',
  },
  {
    id: 'cloud-engineer-resume',
    title: 'Cloud Engineer Resume',
    provider: 'Resume',
    issued_date: '2024',
    details: 'Resume asset for download/view.',
    href: '/assets/Pranjal_Bagade_Cloud_Engineer_Resume-freh.pdf',
  },
];

function Certifications() {
  const [certifications, setCertifications] = useState(fallbackCertifications);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchCertifications()
      .then((data) => {
        if (data && data.length) {
          setCertifications(data);
        }
      })
      .catch(() => {
        setError('Unable to load API data; showing local certificate assets instead.');
      })
      .finally(() => {
        setLoading(false);
      });
  }, []);

  return (
    <section className="space-y-10">
      <SectionHeader title="Certifications" subtitle="Verified cloud excellence" />

      {error && (
        <div className="rounded-3xl border border-red-500/20 bg-red-500/10 p-4 text-sm text-red-200">
          {error}
        </div>
      )}

      <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
        {loading ? (
          <div className="col-span-full rounded-[2rem] border border-white/10 bg-slate-950/70 p-6 shadow-glow backdrop-blur-xl">
            <p className="text-slate-300">Loading certifications...</p>
          </div>
        ) : (
          certifications.map((cert) => (
            <div key={cert.id} className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-6 shadow-glow backdrop-blur-xl">
              <p className="text-sm uppercase tracking-[0.35em] text-slate-400">{cert.provider}</p>
              <h3 className="mt-4 text-xl font-semibold text-white">{cert.title}</h3>
              <p className="mt-3 text-slate-300">{cert.issued_date}</p>
              {cert.details && <p className="mt-4 text-slate-400">{cert.details}</p>}
              {cert.href && (
                <a
                  href={encodeURI(cert.href)}
                  target="_blank"
                  rel="noreferrer"
                  className="mt-6 inline-flex rounded-full border border-cyan-400/20 bg-cyan-500/10 px-4 py-2 text-sm text-cyan-200 transition hover:bg-cyan-400/15"
                >
                  View certificate
                </a>
              )}
            </div>
          ))
        )}
      </div>
    </section>
  );
}

export default Certifications;
