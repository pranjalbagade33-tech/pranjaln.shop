function SkillChip({ label, tone = 'bg-violet-500/15 text-violet-200' }) {
  return (
    <span className={`rounded-full border border-violet-400/30 px-4 py-2 text-sm font-medium ${tone}`}>
      {label}
    </span>
  );
}

export default SkillChip;
