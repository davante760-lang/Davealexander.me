import { FadeIn } from './AnimatedSection'
import { motion } from 'framer-motion'

export default function ResumeDownload() {
  return (
    <section className="py-24 md:py-28 px-6" id="resume">
      <div className="max-w-[860px] mx-auto text-center">
        <FadeIn>
          <motion.a
            href="/DaveAlexanderResume.pdf?v=20261226-reconciled-performance"
            download
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
            className="inline-flex items-center gap-2 bg-accent-strong text-white rounded-xl px-8 py-3.5 text-[17px] font-medium transition-colors hover:bg-accent-strong-hover"
          >
            <svg
              width="16"
              height="16"
              viewBox="0 0 16 16"
              fill="none"
              xmlns="http://www.w3.org/2000/svg"
            >
              <path
                d="M8 2v8m0 0L5 7m3 3l3-3M3 12h10"
                stroke="currentColor"
                strokeWidth="1.5"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            </svg>
            Download Resume (PDF)
          </motion.a>
          <p className="text-text-tertiary text-[14px] mt-3">
            Two-page PDF · Enterprise Account Executive
          </p>
        </FadeIn>
      </div>
    </section>
  )
}
