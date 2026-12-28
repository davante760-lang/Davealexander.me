import { useEffect, useRef, useState } from 'react'
import { useInView, useReducedMotion } from 'framer-motion'

const photos = [
  { src: '/family-boat-portrait.jpg?v=20261227', alt: 'Dave enjoying a boat ride with family' },
  { src: '/family-boat-group.jpg', alt: 'Dave and his family together on a boat' },
  { src: '/family.jpg', alt: 'Dave Alexander with his family', position: 'center top' },
]

export default function FamilySlideshow() {
  const ref = useRef(null)
  const inView = useInView(ref, { amount: 0.15 })
  const reducedMotion = useReducedMotion()
  const [active, setActive] = useState(0)
  const [playback, setPlayback] = useState(null)
  const [pageVisible, setPageVisible] = useState(() => !document.hidden)
  const playing = playback ?? !reducedMotion

  useEffect(() => {
    const updateVisibility = () => setPageVisible(!document.hidden)
    document.addEventListener('visibilitychange', updateVisibility)
    return () => document.removeEventListener('visibilitychange', updateVisibility)
  }, [])

  useEffect(() => {
    if (!playing || !inView || !pageVisible) return
    const timer = window.setInterval(() => setActive(index => (index + 1) % photos.length), 3000)
    return () => window.clearInterval(timer)
  }, [playing, inView, pageVisible, active])

  return (
    <div ref={ref} role="region" aria-roledescription="carousel" aria-label="Family photos">
      <div className="relative aspect-[4/5] rounded-xl overflow-hidden border border-border bg-surface-2">
        {photos.map((photo, index) => (
          <img
            key={photo.src}
            src={photo.src}
            alt={photo.alt}
            aria-hidden={index !== active}
            className={`absolute inset-0 h-full w-full object-cover transition-opacity duration-500 motion-reduce:transition-none ${index === active ? 'opacity-100' : 'opacity-0'}`}
            style={{ objectPosition: photo.position || 'center' }}
            loading="lazy"
            decoding="async"
          />
        ))}
        <div className="pointer-events-none absolute inset-0 rounded-xl ring-1 ring-inset ring-white/5" />
      </div>
      <div className="mt-3 flex items-center justify-between gap-3">
        <div className="flex items-center gap-1" aria-label="Choose a family photo">
          {photos.map((photo, index) => (
            <button
              key={photo.src}
              type="button"
              aria-label={`Show family photo ${index + 1} of ${photos.length}`}
              aria-current={index === active ? 'true' : undefined}
              onClick={() => { setActive(index); setPlayback(false) }}
              className="flex h-8 w-8 items-center justify-center rounded-full focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent"
            >
              <span className={`h-1.5 rounded-full transition-all motion-reduce:transition-none ${index === active ? 'w-5 bg-accent' : 'w-1.5 bg-text-tertiary'}`} />
            </button>
          ))}
        </div>
        <button
          type="button"
          onClick={() => setPlayback(!playing)}
          aria-label={playing ? 'Pause family slideshow' : 'Play family slideshow'}
          className="min-h-8 rounded-md px-2 text-[12px] text-text-secondary hover:text-text-primary focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent"
        >
          {playing ? 'Pause' : 'Play'}
        </button>
      </div>
    </div>
  )
}
