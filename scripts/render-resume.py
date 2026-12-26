"""Render the two-page public resume. Local authoring only: requires reportlab."""
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether

ROOT = Path(__file__).resolve().parent.parent
NAVY = colors.HexColor('#203b61')
INK = colors.HexColor('#202a38')
styles = {
    'name': ParagraphStyle('name', fontName='Helvetica', fontSize=25, leading=29, alignment=TA_CENTER, textColor=NAVY, spaceAfter=6),
    'contact': ParagraphStyle('contact', fontName='Helvetica', fontSize=9.5, leading=13, alignment=TA_CENTER, textColor=INK, spaceAfter=3),
    'intro': ParagraphStyle('intro', fontName='Helvetica', fontSize=9.5, leading=13, alignment=TA_CENTER, textColor=INK, spaceBefore=11, spaceAfter=14),
    'company': ParagraphStyle('company', fontName='Helvetica', fontSize=11.5, leading=15, textColor=INK),
    'date': ParagraphStyle('date', fontName='Helvetica', fontSize=9, leading=15, textColor=INK, alignment=2),
    'role': ParagraphStyle('role', fontName='Helvetica', fontSize=9.2, leading=12, textColor=NAVY, spaceAfter=6),
    'bullet': ParagraphStyle('bullet', fontName='Helvetica', fontSize=9.3, leading=12.6, textColor=INK, leftIndent=15, firstLineIndent=-7, spaceAfter=5),
    'section': ParagraphStyle('section', fontName='Helvetica-Bold', fontSize=11, leading=15, textColor=NAVY, spaceBefore=13, spaceAfter=7),
    'body': ParagraphStyle('body', fontName='Helvetica', fontSize=9.3, leading=13, textColor=INK, spaceAfter=7),
}
parts = []
def p(text, style):
    return Paragraph(escape(text), styles[style])
def job(company, dates, role, bullets):
    title = Table([[p(company, 'company'), p(dates, 'date')]], colWidths=[290, 214])
    title.setStyle(TableStyle([('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0), ('TOPPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 2)]))
    parts.append(KeepTogether([title, p(role, 'role'), p('• ' + bullets[0], 'bullet')]))
    parts.extend(p('• ' + b, 'bullet') for b in bullets[1:])
    parts.append(Spacer(1, 8))
parts.extend([
    p('DAVE ALEXANDER', 'name'),
    p('alexanderdave619@gmail.com | linkedin.com/in/davealexander760', 'contact'),
    p('(760) 207-1299 | Dallas, TX', 'contact'),
    p('Enterprise Account Executive with 8+ years of experience selling SaaS, AI-powered technology, and insurance software. Skilled in translating complex capabilities into clear business value, building executive relationships, and guiding cross-functional buying teams through technology investments. Combines new-business development, consultative discovery, and competitive sales strategy to win customers and support digital transformation.', 'intro'),
])
job('Netradyne', 'January 2026 - Present', 'Enterprise Account Executive | $635K assigned ramp quota | 6-12 month sales cycle', [
    'Closed $1.17M in credited ARR in 2026: $1.16M across seven net-new customer wins plus $16,171 in expansions. Achieved 184.8% of my $635K ramp quota, equivalent to 92.4% of the $1.27M fully ramped annual target.',
    'Carried no assigned quota in Q1 or Q2, then $317,500 in each of Q3 and Q4. Achieved 107.4% in Q3 and 208.1% in Q4, or 157.8% across those two fully ramped quarters.',
    'Averaged $165K ARR per original customer win; closed a $332K ARR competitive displacement spanning 657 vehicles and $1.66M in five-year contract value.',
    'Closed three Samsara and Lytx competitive displacements totaling $691K in original-win ARR, positioning AI risk detection, driver coaching, and fleet visibility against incumbent platforms.',
    'Partnered with Sales Engineering to build executive ROI cases, including a 165-vehicle win supported by projected 4.5x five-year ROI and 10.9-month payback.',
    'Coordinated executive sponsors, safety and operations leaders, IT, legal, and procurement through pilots, security reviews, contract negotiations, and deployment planning.',
])
job('Samsara', 'February 2023 - January 2026', 'Account Executive, Mid-Market | $900K annual quota | 4-6 month sales cycle', [
    'Averaged 118% quota attainment across FY24 and FY25 against a $900K annual quota: 116% in FY24 and 120% in FY25.',
    'Generated approximately $700K in net-new bookings annually, with the remainder of attainment from customer expansions. Estimated 8-9 net-new wins per year from bookings and an $84K average deal size.',
    'Built new vertical playbooks that grew average deal size to $84K through multi-product attach and executive-aligned business cases.',
    'Generated $4-5M in qualified pipeline annually through targeted outbound and executive-led discovery, with approximately 55% self-sourced.',
    'Partnered with Sales Engineering and Marketing on ROI narratives, proof points, and mutual action plans; led a $250K competitive displacement.',
    'Compressed sales cycles approximately 15% on multi-stakeholder deals through earlier executive alignment, sharper qualification, and standardized mutual action plans.',
])
parts.append(PageBreak())
job('Applied Systems', 'June 2021 - February 2023', 'Account Executive, Mid-Market | $800K annual quota | 4-6 month sales cycle', [
    'Finished at 105% against an $800K annual quota, ranking Top 3 on a team of 8 in a year where approximately 50% of the team hit quota.',
    'Closed 18 net-new AMS replacement deals by leading discovery, stakeholder mapping, and ROI business cases across agency principals and operations leaders.',
    'Estimated average deal size of approximately $47K, reconstructed from quota, attainment, and 18 wins; assumes matching periods and revenue coverage.',
    'Built and maintained 3.5x pipeline coverage through targeted prospecting into agencies running legacy AMS platforms and active renewal or contract triggers.',
])
job('EZLynx', 'November 2019 - June 2021', 'Account Executive, SMB | $350K annual quota | 60-90 day sales cycle', [
    'Averaged 101% quota attainment and closed approximately five deals per month (roughly 60 annualized). Estimated average deal size of $5.9K, reconstructed from quota, average attainment, and typical deal volume.',
    'Closed a $42K deal, the SMB team’s largest full-suite AMS replacement that year, through competitive evaluations and multi-location workflow analysis.',
    'Cultivated relationships across agency ownership, accounting, and operations stakeholders, navigating a buying committee to secure a $28K deal.',
    'Managed consultative sales cycles with independent agency principals, addressing operational workflows, data migration, and integration considerations.',
])
job('EZLynx', 'November 2017 - November 2019', 'Business Development Representative', [
    'Generated $400K+ in qualified pipeline within a single quarter by pinpointing agencies assessing outdated AMS replacements and customizing messaging by persona, trigger, and competitor.',
    'Improved connect-to-meeting conversion approximately 25% over a two-quarter baseline by specializing in agencies evaluating legacy replacements.',
    'Spearheaded a lead-scoring initiative that improved lead-to-opportunity conversion approximately 20% across the BDR team.',
    'Cultivated relationships through industry events and targeted outreach, contributing to qualified opportunities averaging approximately $30K in deal size.',
])
parts.extend([
    p('CORE COMPETENCIES', 'section'),
    p('Sales Methodologies', 'company'),
    p('MEDDPICC, Command of the Message, Consultative Discovery, Solution Selling', 'body'),
    p('Technical / Industry', 'company'),
    p('SaaS & Cloud, IoT Connectivity, Data & Analytics, Workflow Automation', 'body'),
    p('Stakeholder Management', 'company'),
    p('C-Suite / VP Alignment, Cross-Functional Coordination, Business Case / ROI', 'body'),
    p('Sales Tools', 'company'),
    p('Salesforce, Outreach, LinkedIn Sales Navigator, Gong, ZoomInfo', 'body'),
])
def footer(canvas, doc):
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(NAVY)
    canvas.drawRightString(558, 27, str(doc.page))
output = ROOT / 'public/DaveAlexanderResume.pdf'
SimpleDocTemplate(str(output), pagesize=(612,792), leftMargin=54, rightMargin=54, topMargin=38, bottomMargin=40, title='Dave Alexander | Enterprise Account Executive', author='Dave Alexander').build(parts, onFirstPage=footer, onLaterPages=footer)
print(output)
