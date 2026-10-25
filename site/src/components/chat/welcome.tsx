import { AgentOrb } from "@/components/agent-orb";
import { GithubIcon, LinkedinIcon } from "@/components/brand-icons";
import { Composer } from "@/components/chat/composer";
import type { SiteContent } from "@/content/types";
import type { ChatStatus } from "@/lib/use-agent-chat";
import { useMediaQuery } from "@/lib/use-media-query";
import { cn } from "@/lib/utils";
import { CornerDownLeftIcon } from "lucide-react";
import { AnimatePresence, motion, type Variants } from "motion/react";
import { useEffect, useRef, useState } from "react";
import { Emphasis } from "@/components/emphasis";
import { LegalDialog } from "@/components/legal-dialog";

interface WelcomeProps {
  content: SiteContent;
  status: ChatStatus;
  remaining: number;
  onSend: (text: string) => void;
  onStop: () => void;
  onOpenCareer: () => void;
}

const LINK = "font-medium text-foreground underline decoration-ochre/60 underline-offset-4 hover:decoration-ochre";

// Une seule séquence d'entrée : la sphère s'allume, puis le texte arrive.
const sequence: Variants = { show: { transition: { staggerChildren: 0.07, delayChildren: 0.25 } } };
const rise: Variants = {
  hidden: { opacity: 0, y: 10 },
  show: { opacity: 1, y: 0, transition: { duration: 0.5, ease: [0.22, 1, 0.36, 1] } },
};

export function Welcome({ content, status, remaining, onSend, onStop, onOpenCareer }: WelcomeProps) {
  const { profile, ui, suggestions } = content;
  const small = useMediaQuery("(max-width: 640px)");
  const reduced = useMediaQuery("(prefers-reduced-motion: reduce)");
  const inline = useRef<HTMLDivElement>(null);
  const [inlineVisible, setInlineVisible] = useState(true);
  const docked = small && !inlineVisible;

  useEffect(() => {
    const target = inline.current;
    if (!small || !target) return;
    const observer = new IntersectionObserver(([entry]) => setInlineVisible(entry.isIntersecting), { threshold: 0.5 });
    observer.observe(target);
    return () => observer.disconnect();
  }, [small]);

  return (
    <main className="relative flex flex-1 flex-col overflow-y-auto">
      {/* La lumière de la sphère, posée sur le fond */}
      <div
        aria-hidden
        className="pointer-events-none absolute inset-x-0 top-0 h-[520px] bg-[radial-gradient(closest-side,var(--glow),transparent)] [background-position:50%_0%] [background-repeat:no-repeat] [background-size:min(900px,140%)_100%]"
      />

      <motion.div
        animate="show"
        className="relative mx-auto my-auto flex w-full max-w-2xl flex-col items-center px-4 pt-6 pb-10 text-center sm:px-6"
        initial={reduced ? false : "hidden"}
        variants={sequence}
      >
        <motion.div
          animate={{ opacity: 1, scale: 1 }}
          initial={reduced ? false : { opacity: 0, scale: 0.92 }}
          transition={{ duration: 0.9, ease: [0.22, 1, 0.36, 1] }}
        >
          <AgentOrb active={status !== "ready"} dot={small ? 2 : 3} size={small ? 168 : 232} />
        </motion.div>

        <motion.h1
          className="-mt-2 font-display font-semibold text-[44px] leading-[0.95] tracking-[-0.04em] sm:text-[72px]"
          variants={rise}
        >
          {profile.name}
        </motion.h1>
        {/* Une idée par ligne : ce qu'il fait, d'où il vient. La disponibilité vient après, à part. */}
        <motion.div className="mt-5 max-w-[60ch] space-y-1 text-[17px] text-muted-foreground leading-[1.6] sm:text-[18.5px]" variants={rise}>
          {profile.intro.split("\n").map((line) => (
            <p className="text-balance" key={line}>
              <Emphasis text={line} />
            </p>
          ))}
        </motion.div>
        <motion.p className="mt-4 max-w-[60ch] text-balance text-[15px] text-muted-foreground" variants={rise}>
          {profile.availability}
        </motion.p>

        {/* L'agent parle le premier : une bulle de chat se comprend sans explication, même hors du métier. */}
        <motion.div className="mt-10 flex w-full items-start gap-3 text-left" variants={rise}>
          <AgentOrb className="mt-1" dot={1.5} size={34} />
          <p className="rounded-2xl rounded-tl-md border bg-card px-4 py-3 text-[15px] leading-relaxed shadow-[0_1px_2px_rgb(42_32_25/0.05)]">
            {ui.greeting}
          </p>
        </motion.div>

        <motion.div className="mt-4 w-full text-left" ref={inline} variants={rise}>
          <motion.div layoutId="composer">
            <Composer autoFocus content={content} onSend={onSend} onStop={onStop} remaining={remaining} rotate status={status} />
          </motion.div>
        </motion.div>

        <motion.div className="mt-6 w-full" variants={rise}>
          <p className="mb-2.5 text-left text-[13.5px] text-muted-foreground sm:text-center">{ui.suggestionsLead}</p>
          {/* Sur téléphone, une question par ligne, pleine largeur : un bouton à toucher, pas une étiquette. */}
          <div className="flex flex-col gap-2 sm:flex-row sm:flex-wrap sm:justify-center">
            {suggestions.map((s) => (
              <button
                className="group flex items-center justify-between gap-3 rounded-xl border border-ochre/25 bg-card px-4 py-2.5 text-left text-[14.5px] transition-colors hover:border-ochre/60 disabled:pointer-events-none disabled:opacity-50 sm:rounded-full sm:py-1.5 sm:text-[13.5px]"
                disabled={remaining === 0}
                key={s}
                onClick={() => onSend(s)}
                type="button"
              >
                {s}
                <CornerDownLeftIcon aria-hidden className="size-4 shrink-0 text-ochre transition-transform group-hover:translate-x-0.5 sm:size-3.5" />
              </button>
            ))}
          </div>
        </motion.div>

        <motion.p className="mt-12 text-muted-foreground text-sm" variants={rise}>
          {ui.noTime}{" "}
          <button className={LINK} onClick={onOpenCareer} type="button">
            {ui.careerInline}
          </button>
          ,{" "}
          <a className={LINK} download href={profile.cvUrl}>
            {ui.cvInline}
          </a>{" "}
          {ui.or}{" "}
          <a className={LINK} href={`mailto:${profile.email}`}>
            {profile.email}
          </a>
          <span className="ml-2 inline-flex translate-y-0.5 gap-1 align-baseline">
            <a aria-label="LinkedIn" className="rounded-md p-1 text-muted-foreground transition-colors hover:text-foreground" href={profile.linkedin} rel="noopener" target="_blank">
              <LinkedinIcon className="size-4" />
            </a>
            <a aria-label="GitHub" className="rounded-md p-1 text-muted-foreground transition-colors hover:text-foreground" href={profile.github} rel="noopener" target="_blank">
              <GithubIcon className="size-4" />
            </a>
          </span>
        </motion.p>
      </motion.div>

      {/* Collé au bas de la fenêtre, même sur un grand écran ; repoussé sous le contenu s'il manque de place. */}
      <footer className={cn("relative flex justify-center px-4 pt-2 pb-5", docked && "pb-28")}>
        <LegalDialog legal={content.legal} />
      </footer>

      {/* Sur téléphone, dès que le champ quitte l'écran, une barre de saisie reste en bas, comme dans une messagerie. */}
      <AnimatePresence>
        {docked && (
          <motion.div
            animate={{ y: 0 }}
            className="fixed inset-x-0 bottom-0 z-20 border-t bg-background/90 px-3 pt-2.5 pb-[max(0.75rem,env(safe-area-inset-bottom))] backdrop-blur"
            exit={{ y: "110%" }}
            initial={reduced ? false : { y: "110%" }}
            transition={{ duration: 0.3, ease: [0.22, 1, 0.36, 1] }}
          >
            <Composer content={content} onSend={onSend} onStop={onStop} remaining={remaining} status={status} />
          </motion.div>
        )}
      </AnimatePresence>
    </main>
  );
}
