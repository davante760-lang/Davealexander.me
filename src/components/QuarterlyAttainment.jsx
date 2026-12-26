import { FadeIn, SectionTitle } from './AnimatedSection'

const rows = [
  { period: 'FY23 · ramp', company: 'Samsara', quota: '$900K annual quota', quarters: ['65%', '85%', '118%', '136%'], annual: '101%' },
  { period: 'FY24', company: 'Samsara', quota: '$900K annual quota', quarters: ['100%', '108%', '122%', '134%'], annual: '116%' },
  { period: 'FY25', company: 'Samsara', quota: '$900K annual quota', quarters: ['105%', '110%', '118%', '147%'], annual: '120%' },
  { period: '2026 · full-target comparison', company: 'Netradyne', quota: '$317,500 quarterly / $1.27M annually', quarters: ['0%', '54.0%', '107.4%', '208.1%'], annual: '92.4%' },
]

export default function QuarterlyAttainment() {
  return (
    <section id="attainment" className="py-24 md:py-28 px-6">
      <div className="max-w-[860px] mx-auto">
        <FadeIn>
          <SectionTitle eyebrow="PERFORMANCE DETAIL" title="Quarterly Attainment" />
        </FadeIn>
        <FadeIn delay={0.1}>
          <div className="overflow-x-auto rounded-xl border border-border bg-surface-1" tabIndex="0">
            <table className="w-full min-w-[700px] border-collapse text-[15px]">
              <caption className="sr-only">Annual quota and quarterly attainment at Samsara for FY23 through FY25 and Netradyne for 2026</caption>
              <thead>
                <tr className="bg-surface-3 text-text-primary">
                  {['Period / Company', 'Q1', 'Q2', 'Q3', 'Q4', 'Annual attainment'].map((heading, index) => (
                    <th key={heading} scope="col" className={`px-4 py-3.5 font-medium border-b border-border ${index === 0 ? 'text-left' : 'text-center'}`}>{heading}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {rows.map((row) => (
                  <tr key={row.period} className="border-b border-border-light last:border-b-0 even:bg-surface-2/40">
                    <th scope="row" className="px-4 py-3.5 text-left font-medium text-text-primary whitespace-nowrap">
                      <span className="block">{row.period}</span>
                      <span className="block mt-1 font-normal text-text-secondary">
                        {row.company} <span className="text-text-tertiary">· {row.quota}</span>
                      </span>
                    </th>
                    {row.quarters.map((value, index) => (
                      <td key={`${row.period}-${index}`} className="px-4 py-3.5 text-center text-text-secondary whitespace-nowrap">
                        {value}
                      </td>
                    ))}
                    <td className="px-4 py-3.5 text-center font-semibold text-teal whitespace-nowrap">
                      {row.annual}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="text-[14px] text-text-tertiary leading-relaxed mt-3">
            Netradyne percentages above compare all credited ARR with the fully ramped target of
            $317,500 each quarter and $1.27M annually. My actual assigned quota was $635K:
            no quota in Q1 or Q2, then $317,500 in each of Q3 and Q4. Annual ramp attainment was
            184.8%; combined Q3–Q4 attainment was 157.8%. Q1/Q2 assigned-quota attainment is N/A.
          </p>
          <p className="text-[14px] text-text-tertiary leading-relaxed mt-2">
            2026 credited ARR by quarter: Q1 $0; Q2 $171,574.50; Q3 $340,995; Q4 $660,749.99.
            Total: $1,173,319.49, including $16,171 in expansions. Seven original customer wins
            totaled $1,157,148.49, averaging approximately $165K ARR per win.
          </p>
        </FadeIn>
      </div>
    </section>
  )
}
