# report_generator.py
import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
from reportlab.lib import colors
import pandas as pd

def generate_campaign_report(scored_df: pd.DataFrame, outreach_df: pd.DataFrame, output_path="reports/clinic_campaign_report.pdf") -> str:
    """Generate production-ready executive PDF report"""
    os.makedirs("reports", exist_ok=True)
    
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=54,
        leftMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    story = []
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=22,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#555555'),
        spaceAfter=15
    )
    
    heading_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2c3e50'),
        spaceBefore=12,
        spaceAfter=8
    )
    
    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6
    )

    # Header Banner Elements
    story.append(Paragraph("🏥 Clinic Growth AI Agent Pro", title_style))
    story.append(Paragraph(f"Executive Campaign Performance & Lead Intelligence Report", subtitle_style))
    story.append(Paragraph(f"<b>Generated On:</b> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", body_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#1f77b4'), spaceAfter=15))
    
    # Executive Summary Metrics
    story.append(Paragraph("📊 Executive Summary", heading_style))
    
    total = len(scored_df)
    score_col = "lead_score" if "lead_score" in scored_df.columns else "score"
    hot = len(scored_df[scored_df[score_col] == "Hot"]) if score_col in scored_df.columns else 0
    warm = len(scored_df[scored_df[score_col] == "Warm"]) if score_col in scored_df.columns else 0
    cold = len(scored_df[scored_df[score_col] == "Cold"]) if score_col in scored_df.columns else 0
    
    summary_data = [
        ["Performance Metric", "Total Count", "Conversion Share"],
        ["Total Leads Processed", str(total), "100.0%"],
        ["🔥 Hot Leads (Immediate Action)", str(hot), f"{round((hot/total)*100, 1) if total > 0 else 0}%"],
        ["🟡 Warm Leads (Nurturing Pipeline)", str(warm), f"{round((warm/total)*100, 1) if total > 0 else 0}%"],
        ["❄️ Cold Leads (Long-term Re-engagement)", str(cold), f"{round((cold/total)*100, 1) if total > 0 else 0}%"],
    ]
    
    summary_table = Table(summary_data, colWidths=[3.0*inch, 1.75*inch, 2.25*inch])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f77b4')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f8f9fa')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dcdcdc')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fdfdfd')])
    ]))
    
    story.append(summary_table)
    story.append(Spacer(1, 0.25*inch))
    
    # Priority Hot Leads Section
    story.append(Paragraph("🔥 High-Priority Action List (Hot Leads)", heading_style))
    story.append(Paragraph("The following patient inquiries exhibit immediate clinical necessity and high conversion value. Immediate telephone outreach is recommended.", body_style))
    story.append(Spacer(1, 0.1*inch))
    
    hot_leads = scored_df[scored_df[score_col] == "Hot"] if score_col in scored_df.columns else pd.DataFrame()
    if len(hot_leads) > 0:
        for _, lead in hot_leads.iterrows():
            lead_box_text = f"<b>{lead.get('name')}</b> | 📞 {lead.get('phone')} | <b>Service:</b> {lead.get('service_interest')}<br/>" \
                            f"<i>Rationale:</i> {lead.get('score_reason', 'N/A')}<br/>" \
                            f"<b>Recommended Protocol:</b> {lead.get('recommended_action', 'Contact immediately')}"
            story.append(Paragraph(lead_box_text, body_style))
            story.append(Spacer(1, 0.08*inch))
    else:
        story.append(Paragraph("<i>No hot leads identified in the current batch.</i>", body_style))
    
    story.append(PageBreak())
    
    # Outreach Blueprint Section
    story.append(Paragraph("✉️ AI-Generated Multi-Channel Outreach Templates", heading_style))
    story.append(Paragraph("Pre-compiled customized outreach scripts ready for administrative staff deployment.", body_style))
    story.append(Spacer(1, 0.15*inch))
    
    if len(outreach_df) > 0:
        for _, msg in outreach_df.iterrows():
            msg_card = f"<b>Patient:</b> {msg.get('name')} ({msg.get('lead_score', 'Warm')}) | <b>Service:</b> {msg.get('service_interest')}<br/>" \
                       f"<b>Subject:</b> {msg.get('outreach_subject')}<br/>" \
                       f"<b>Email Body:</b> \"{msg.get('outreach_message')}\"<br/>" \
                       f"<b>WhatsApp Script:</b> \"{msg.get('whatsapp_message')}\"<br/>" \
                       f"<b>CTA:</b> {msg.get('call_to_action')}"
            story.append(Paragraph(msg_card, body_style))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#e0e0e0'), spaceAfter=10, spaceBefore=5))
    else:
        story.append(Paragraph("<i>No outreach assets generated yet.</i>", body_style))
        
    # Footer Note
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<i>Clinic Growth AI Agent Pro — Automated Client Acquisition Portfolio System</i>", ParagraphStyle('FooterStyle', parent=styles['Normal'], fontSize=8, textColor=colors.HexColor('#888888'))))
    
    doc.build(story)
    return output_path