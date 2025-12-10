from django.db import models
from django.utils import timezone
from django.utils.text import slugify



class MemorandumAndArticles(models.Model):
    title = models.CharField(
        max_length=255,
        blank=True,  # makes it optional in forms/admin
        default="Memorandum of Association (MoA) and Articles of Association (AoA)"
    )
    document = models.FileField(upload_to='moa_aoa/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Memorandum of Association (MoA) and Articles of Association (AoA)"
        verbose_name_plural = "Memorandum of Association (MoA) and Articles of Association (AoA)"

    def __str__(self):
        return self.title


class MediaAgreementsDocument(models.Model):
    title = models.CharField(
        max_length=255,
        blank=True,
        default="Agreements with Media Companies"
    )
    document = models.FileField(upload_to='media_agreements/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Agreements with Media Companies"
        verbose_name_plural = "Agreements with Media Companies"

    def __str__(self):
        return self.title


class PublicDepositsCircular(models.Model):
    title = models.CharField(
        max_length=255,
        blank=True,
        default="Circular or Advertisement for Public Deposits"
    )
    document = models.FileField(upload_to='public_deposits/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Circular or Advertisement for Public Deposits"
        verbose_name_plural = "Circular or Advertisement for Public Deposits"

    def __str__(self):
        return self.title

from django.db import models
from django.utils import timezone

QUARTERLY_SECTIONS = [
    ('Detailed Financial Results', 'Detailed Financial Results'),
    ('Investor Presentations', 'Investor Presentations'),
    ('Key Financial Parameters', 'Key Financial Parameters'),
    ('Accompanying Press Releases', 'Accompanying Press Releases'),
]

QUARTER_CHOICES = [
    ('Q1', 'Q1'),
    ('Q2', 'Q2'),
    ('Q3', 'Q3'),
    ('Q4', 'Q4'),
]

class QuarterlyResultsDocument(models.Model):
    section = models.CharField(max_length=50, choices=QUARTERLY_SECTIONS)
    title = models.CharField(max_length=255)
    document = models.FileField(upload_to='financials/quarterly_results/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    quarter = models.CharField(max_length=2, choices=QUARTER_CHOICES, default='Q1')
    year = models.CharField(max_length=20, help_text="Enter financial year (e.g., FY 2024-25)")
    report_date = models.DateField(default=timezone.now)

    class Meta:
        verbose_name = "Quarterly Results Document"
        verbose_name_plural = "Quarterly Results Documents"

    def __str__(self):
        return f"{self.section}: {self.title} ({self.quarter} {self.year})"


PRESS_RELEASE_SECTIONS = [
    ('Company Press Releases', 'Company Press Releases'),
    # Add more sections here in the future
]

class PressReleaseDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=PRESS_RELEASE_SECTIONS,
        default='Company Press Releases',
        help_text="Select the section this press release belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the press release")
    document = models.FileField(upload_to='news/press_releases/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Press Release Document"
        verbose_name_plural = "Press Release Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

    # models.py

CORPORATE_ACTION_SECTIONS = [
    ('Corporate Actions', 'Corporate Actions'),
    # Add more sections in the future if needed
]

class CorporateActionDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=CORPORATE_ACTION_SECTIONS,
        default='Corporate Actions',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the corporate action")
    document = models.FileField(upload_to='news/corporate_actions/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Corporate Action Document"
        verbose_name_plural = "Corporate Action Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

SCHEDULE_ANALYST_SECTIONS = [
    ('Schedule of Analyst/Institutional Investor Meets', 'Schedule of Analyst/Institutional Investor Meets'),
    ('Presentations During Events', 'Presentations During Events'),
]

class AnalystMeetDocument(models.Model):
    section = models.CharField(
        max_length=150,
        choices=SCHEDULE_ANALYST_SECTIONS,
        default='Schedule of Analyst/Institutional Investor Meets',
        help_text="Select the section this document belongs to."
    )
    event_name = models.CharField(max_length=255, blank=True, help_text="Name of the event/meeting")
    event_date = models.DateField(
        blank=True, null=True,
        help_text="Date of the event (used to classify as Upcoming/Previous automatically)"
    )
    event_datetime_info = models.CharField(
        max_length=255,
        blank=True,
        help_text="Additional event details (e.g., time/location) for display purposes"
    )
    event_location = models.CharField(max_length=255, blank=True, help_text="Location of the event")
    title = models.CharField(max_length=255, help_text="Title or description of the main document")
    document = models.FileField(
        upload_to='news/analyst_meets/',
        help_text="Upload the main presentation/schedule (PDF/PPT/PPTX)"
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Schedule of Analyst/Investor Meet Document"
        verbose_name_plural = "Schedule of Analyst/Investor Meet Documents"

    def __str__(self):
        return f"{self.event_name} - {self.section}: {self.title}"

class AnalystMeetSupportingFile(models.Model):
    analyst_meet = models.ForeignKey(
        AnalystMeetDocument,
        on_delete=models.CASCADE,
        related_name='supporting_files',
        help_text="Link to the corresponding Analyst Meet Document"
    )
    file = models.FileField(
        upload_to='news/analyst_meets/supporting/',
        help_text="Upload supporting document"
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Supporting File for Analyst Meet"
        verbose_name_plural = "Supporting Files for Analyst Meets"

    def __str__(self):
        return f"Supporting file for {self.analyst_meet.event_name or '[Unnamed Event]'} - {self.analyst_meet.title}"


NOTICES_MEETING_SECTIONS = [
    ('General Meetings', 'General Meetings'),
    ('E-voting Meetings', 'E-voting Meetings'),
    ('Postal Ballots', 'Postal Ballots'),
    ('Creditor Meetings', 'Creditor Meetings'),
]

class NoticesOfMeetingDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=NOTICES_MEETING_SECTIONS,
        default='General Meetings',
        help_text="Select the section this notice belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the notice")
    document = models.FileField(upload_to='news/notices_of_meetings/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Notice of Meeting Document"
        verbose_name_plural = "Notices of Meeting Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

CHANGES_NAME_SECTIONS = [
    ('Changes in Name', 'Changes in Name'),
    # Add more sections if needed later
]

class ChangesInNameDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=CHANGES_NAME_SECTIONS,
        default='Changes in Name',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the document")
    document = models.FileField(upload_to='company_changes/changes_in_name/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Changes in Name Document"
        verbose_name_plural = "Changes in Name Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"


STOCK_EXCHANGE_SECTIONS = [
    ('Stock Exchange Disclosures (Reg 30)', 'Stock Exchange Disclosures (Reg 30)'),
]

class StockExchangeDisclosureDocument(models.Model):
    section = models.CharField(
        max_length=150,
        choices=STOCK_EXCHANGE_SECTIONS,
        default='Stock Exchange Disclosures (Reg 30)',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Document title or short description")
    document = models.FileField(upload_to='disclosures/stock_exchange/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Stock Exchange Disclosure Document"
        verbose_name_plural = "Stock Exchange Disclosure Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"


SUBSISTING_AGREEMENT_SECTIONS = [
    ('Subsisting Agreements', 'Subsisting Agreements'),
    # You can add more sections later if needed
]

class SubsistingAgreementDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=SUBSISTING_AGREEMENT_SECTIONS,
        default='Subsisting Agreements',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the agreement")
    document = models.FileField(upload_to='company_agreements/subsisting/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Subsisting Agreement Document"
        verbose_name_plural = "Subsisting Agreement Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

CREDIT_RATINGS_SECTIONS = [
    ('Credit Ratings', 'Credit Ratings'),
]

class CreditRatingDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=CREDIT_RATINGS_SECTIONS,
        default='Credit Ratings',
        help_text="Section this credit rating document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Document title or description")
    document = models.FileField(upload_to='financials/credit_ratings/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Credit Rating Document"
        verbose_name_plural = "Credit Rating Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

STATEMENTS_DEVIATION_SECTIONS = [
    ('Statements of Deviation/Variation', 'Statements of Deviation/Variation'),
]

class StatementsDeviationDocument(models.Model):
    section = models.CharField(
        max_length=150,
        choices=STATEMENTS_DEVIATION_SECTIONS,
        default='Statements of Deviation/Variation',
        help_text="Section this deviation/variation document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Document title or description")
    document = models.FileField(upload_to='financials/statements_deviation/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Statement of Deviation/Variation Document"
        verbose_name_plural = "Statements of Deviation/Variation Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

OFFER_DOCUMENTS_SECTIONS = [
    ('Offer Documents (IPO related)', 'Offer Documents (IPO related)'),
    ('Draft Offer Document','Draft Offer Document'),
    ('Final Offer Documents','Final Offer Documents'),
    ('Updated DRHP-I (for pre-filed offer documents)','Updated DRHP-I (for pre-filed offer documents)'),
    ('Draft Letter of Offer','Draft Letter of Offer'),
    ('Letter of Offer','Letter of Offer'),
    ('Abridged Prospectus/Letter of Offer','Abridged Prospectus/Letter of Offer'),
    ('Material documents and contracts for inspection (as disclosed in Offer Document)','Material documents and contracts for inspection (as disclosed in Offer Document)')

]

class OfferDocument(models.Model):
    section = models.CharField(
        max_length=150,
        choices=OFFER_DOCUMENTS_SECTIONS,
        default='Offer Documents (IPO related)',
        help_text="Section this offer document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Document title or description")
    document = models.FileField(upload_to='financials/offer_documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Offer Document"
        verbose_name_plural = "Offer Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

PREFERENTIAL_CERTIFICATES_SECTIONS = [
    ('Preferential Issue Certificates / Valuation Reports', 'Preferential Issue Certificates / Valuation Reports'),
    ('Copies of Practicing Company Secretaries certificate for preferential issues','Copies of Practicing Company Secretaries certificate for preferential issues'),
    ('Valuation reports ','Valuation reports'),
]

class PreferentialIssueCertificate(models.Model):
    section = models.CharField(
        max_length=150,
        choices=PREFERENTIAL_CERTIFICATES_SECTIONS,
        default='Preferential Issue Certificates / Valuation Reports',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the certificate/report")
    document = models.FileField(upload_to='financials/preferential_certificates/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Preferential Issue Certificate / Valuation Report"
        verbose_name_plural = "Preferential Issue Certificates / Valuation Reports"

    def __str__(self):
        return f"{self.section}: {self.title}"

QIB_PLACEMENT_SECTIONS = [
    ('QIB Placement Documents', 'QIB Placement Documents'),
    ('Preliminary placement documents','Preliminary placement documents'),
    ('Final placement documents for QIBs','Final placement documents for QIBs')
]

class QIBPlacementDocument(models.Model):
    section = models.CharField(
        max_length=150,
        choices=QIB_PLACEMENT_SECTIONS,
        default='QIB Placement Documents',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the document")
    document = models.FileField(upload_to='financials/qib_placement/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "QIB Placement Document"
        verbose_name_plural = "QIB Placement Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

STATUTORY_FILINGS_SECTIONS = [
    ('Statutory Filings', 'Statutory Filings'),
]

class StatutoryFilingDocument(models.Model):
    section = models.CharField(
        max_length=150,
        choices=STATUTORY_FILINGS_SECTIONS,
        default='Statutory Filings',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the statutory filing")
    document = models.FileField(upload_to='financials/statutory_filings/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Statutory Filing Document"
        verbose_name_plural = "Statutory Filing Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"


SEC_FILINGS_SECTIONS = [
    ('SEC Filings', 'SEC Filings'),
]

class SECFilingsDocument(models.Model):
    section = models.CharField(
        max_length=150,
        choices=SEC_FILINGS_SECTIONS,
        default='SEC Filings',
        help_text="Section for SEC filings."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the SEC filing")
    document = models.FileField(upload_to='financials/sec_filings/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "SEC Filing Document"
        verbose_name_plural = "SEC Filings Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

SHAREHOLDING_PATTERN_SECTIONS = [
    ('Shareholding Pattern', 'Shareholding Pattern'),
    # Add more sections if needed in the future
]

class ShareholdingPatternDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=SHAREHOLDING_PATTERN_SECTIONS,
        default='Shareholding Pattern',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the document")
    document = models.FileField(upload_to='shareholding_pattern/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Shareholding Pattern Document"
        verbose_name_plural = "Shareholding Pattern Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

POSTAL_BALLOT_SECTIONS = [
    ('Postal Ballot', 'Postal Ballot'),
    # Add more categories later if needed
]

class PostalBallotDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=POSTAL_BALLOT_SECTIONS,
        default='Postal Ballot',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the postal ballot document")
    document = models.FileField(upload_to='company_documents/postal_ballot/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Postal Ballot Document"
        verbose_name_plural = "Postal Ballot Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

UNCLAIMED_DIVIDEND_SECTIONS = [
    ('Unclaimed Dividend & Shares', 'Unclaimed Dividend & Shares'),
    ('List of persons with unpaid dividends','List of persons with unpaid dividends'),
    ('Statement of unclaimed/unpaid amounts (Form IEPF-2) for past seven financial years','Statement of unclaimed/unpaid amounts (Form IEPF-2) for past seven financial years')
    # Add more sections later if needed
]

class UnclaimedDividendDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=UNCLAIMED_DIVIDEND_SECTIONS,
        default='Unclaimed Dividend & Shares',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the unclaimed dividend document")
    document = models.FileField(upload_to='company_documents/unclaimed_dividend/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Unclaimed Dividend & Shares Document"
        verbose_name_plural = "Unclaimed Dividend & Shares Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"


INVESTOR_GRIEVANCE_SECTIONS = [
    ('Investor Grievance Redressal', 'Investor Grievance Redressal'),
    ('Email address for grievance redressal','Email address for grievance redressal'),
    ('Contact information for designated officials handling investor grievances','Contact information for designated officials handling investor grievances')
]

class InvestorGrievanceDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=INVESTOR_GRIEVANCE_SECTIONS,
        default='Investor Grievance Redressal',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the grievance redressal document")
    document = models.FileField(upload_to='investor/investor_grievance/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Investor Grievance Redressal Document"
        verbose_name_plural = "Investor Grievance Redressal Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

RTA_DETAILS_SECTIONS = [
    ('Registrar & Transfer Agent Details', 'Registrar & Transfer Agent Details'),
    # Add more sections in the future if needed
]

class RTADetailsDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=RTA_DETAILS_SECTIONS,
        default='Registrar & Transfer Agent Details',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the RTA document")
    document = models.FileField(upload_to='investor/rta_details/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "RTA Details Document"
        verbose_name_plural = "RTA Details Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

MANDATORY_RTA_SECTIONS = [
    ('Mandatory RTA Documents', 'Mandatory RTA Documents'),
    ('PAN','PAN'),
    ('Nomination','Nomination'),
    ('Contact details','Contact details'),
    ('Bank account details','Bank account details'),
    ('Specimen signature','Specimen signature'),
]

class MandatoryRTADocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=MANDATORY_RTA_SECTIONS,
        default='Mandatory RTA Documents',
        help_text="Select the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the document")
    document = models.FileField(upload_to='rta/mandatory_documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Mandatory RTA Document"
        verbose_name_plural = "Mandatory RTA Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

EMPLOYEE_BENEFIT_SECTIONS = [
    ('Employee Benefit Schemes', 'Employee Benefit Schemes'),
]

class EmployeeBenefitSchemeDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=EMPLOYEE_BENEFIT_SECTIONS,
        default='Employee Benefit Schemes',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the document")
    document = models.FileField(upload_to='employee/benefit_schemes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Employee Benefit Scheme Document"
        verbose_name_plural = "Employee Benefit Scheme Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

ODR_SECTIONS = [
    ('Online Dispute Resolution', 'Online Dispute Resolution'),
]

class OnlineDisputeResolutionDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=ODR_SECTIONS,
        default='Online Dispute Resolution',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the document")
    document = models.FileField(upload_to='disputes/online_dispute_resolution/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Online Dispute Resolution Document"
        verbose_name_plural = "Online Dispute Resolution Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

# keep your existing choices EXACTLY
COMMITTEE_SECTIONS = [
    ('Audit Committee', 'Audit Committee'),
    ('Nomination & Remuneration Committee (NRC)', 'Nomination & Remuneration Committee (NRC)'),
    ('Stakeholders Relationship Committee (SRC)', 'Stakeholders Relationship Committee (SRC)'),
    ('Risk Management Committee (RMC)', 'Risk Management Committee (RMC)'),
    ('CSR Committee', 'CSR Committee'),
    ('IPO Committee', 'IPO Committee'),
    ('Management Sub Committee', 'Management Sub Committee'),
]

class CommitteeCompositionDocument(models.Model):
    """
    Use this instead of file documents.
    Required fields: name, photo, designation, order.
    """
    section = models.CharField(
        max_length=100,
        choices=COMMITTEE_SECTIONS,                  # dropdown stays the same
        default='Committee Composition',
        help_text="Section this entry belongs to."
    )
    name = models.CharField(max_length=255)          # REQUIRED
    designation = models.CharField(max_length=255)   # REQUIRED
    photo = models.ImageField(                       # REQUIRED
        upload_to='governance/committee_composition/photos/'
    )
    display_order = models.PositiveIntegerField()    # REQUIRED

    class Meta:
        verbose_name = "Committee Composition (Image Entry)"
        verbose_name_plural = "Committee Composition (Image Entries)"
        ordering = ["section", "display_order", "name"]

    def __str__(self):
        return f"{self.section}: {self.name} — {self.designation}"


TERMS_APPOINTMENT_SECTIONS = [
    ('Terms of Appointment of Independent Directors', 'Terms of Appointment of Independent Directors'),
]

class TermsAppointmentDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=TERMS_APPOINTMENT_SECTIONS,
        default='Terms of Appointment of Independent Directors',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the appointment terms document")
    document = models.FileField(upload_to='governance/terms_appointment/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Terms of Appointment Document"
        verbose_name_plural = "Terms of Appointment Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

CODE_OF_CONDUCT_SECTIONS = [
    ('Code of Conduct', 'Code of Conduct'),
    ('For Board of Directors','For Board of Directors'),
    ('For Senior Management Personnel','For Senior Management Personnel')
]

class CodeOfConductDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=CODE_OF_CONDUCT_SECTIONS,
        default='Code of Conduct',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the code of conduct document")
    document = models.FileField(upload_to='governance/code_of_conduct/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Code of Conduct Document"
        verbose_name_plural = "Code of Conduct Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

FAMILIARIZATION_SECTIONS = [
    ('Familiarization Programs', 'Familiarization Programs'),
    ('Number of programs attended (during year and cumulatively)','Number of programs attended (during year and cumulatively)'),
    ('Number of hours spent (during year and cumulatively)','Number of hours spent (during year and cumulatively)'),
    ('Other relevant details','Other relevant details')
]

class FamiliarizationProgramDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=FAMILIARIZATION_SECTIONS,
        default='Familiarization Programs',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the familiarization program")
    document = models.FileField(upload_to='governance/familiarization_programs/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Familiarization Program Document"
        verbose_name_plural = "Familiarization Program Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

VIGIL_POLICY_SECTIONS = [
    ('Vigil Mechanism/Whistle Blower Policy', 'Vigil Mechanism/Whistle Blower Policy'),
]

class VigilMechanismDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=VIGIL_POLICY_SECTIONS,
        default='Vigil Mechanism/Whistle Blower Policy',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the vigil mechanism document")
    document = models.FileField(upload_to='governance/vigil_mechanism/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Vigil Mechanism Document"
        verbose_name_plural = "Vigil Mechanism Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

POLICIES_SECTIONS = [
    ('Policies', 'Policies'),
    ('Policy for Determination of Materiality','Policy for Determination of Materiality'),
    ('Policy on dealing with related party transactions','Policy on dealing with related party transactions'),
    ('Policy for determining material subsidiaries','Policy for determining material subsidiaries'),
    ('Dividend Distribution Policy','Dividend Distribution Policy'),
    ('Nomination and Remuneration Policy','Nomination and Remuneration Policy'),
    ('CSR Policy and Projects','CSR Policy and Projects'),
    ('Code of practices and procedures for fair disclosure of UPSI','Code of practices and procedures for fair disclosure of UPSI'),
    ('Other relevant policies (e.g., Anti-Bribery, POSH)','Other relevant policies (e.g., Anti-Bribery, POSH)'),
    ('Archival Policy','Archival Policy'),
    ('Code of Conduct for Employees and Connected Persons','Code of Conduct for Employees and Connected Persons'),
    ('Code of Conduct for Board of Directors (BoD)','Code of Conduct for Board of Directors (BoD)'),
    ('Familiarisation Policy','Familiarisation Policy'),
    ('Succession Planning Policy','Succession Planning Policy'),
    ('Preservation of Documents Policy','Preservation of Documents Policy'),
    ('Whistleblower Policy','Whistleblower Policy'),
    ('Risk Management Policy','Risk Management Policy'),
    ('Terms and conditions of appointment of independent directors','Terms and conditions of appointment of independent directors'),
    ('Materiality Policy','Materiality Policy'),

]

class PoliciesDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=POLICIES_SECTIONS,
        default='Policies',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the policy document")
    document = models.FileField(upload_to='governance/policies/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Policies Document"
        verbose_name_plural = "Policies Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

SECRETARIAL_COMPLIANCE_SECTIONS = [
    ('Secretarial Compliance Report', 'Secretarial Compliance Report'),
]

class SecretarialComplianceDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=SECRETARIAL_COMPLIANCE_SECTIONS,
        default='Secretarial Compliance Report',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the secretarial compliance report")
    document = models.FileField(upload_to='governance/secretarial_compliance/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Secretarial Compliance Document"
        verbose_name_plural = "Secretarial Compliance Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"

CORPORATE_GOVERNANCE_SECTIONS = [
    ('Corporate Governance Reports', 'Corporate Governance Reports'),
]

class CorporateGovernanceReport(models.Model):
    section = models.CharField(
        max_length=100,
        choices=CORPORATE_GOVERNANCE_SECTIONS,
        default='Corporate Governance Reports',
        help_text="Section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the corporate governance report")
    document = models.FileField(upload_to='governance/corporate_governance_reports/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Corporate Governance Report"
        verbose_name_plural = "Corporate Governance Reports"

    def __str__(self):
        return f"{self.section}: {self.title}"

# models.py
class AnnualReports(models.Model):
    SECTION_CHOICES = [
        ('Annual Report', 'Annual Report'),
        ('Consolidated', 'Consolidated'),
        ('Business Responsibility Report', 'Business Responsibility Report'),
        ('Integrated Report', 'Integrated Report'),
        ('Others', 'Others'),
    ]

    title = models.CharField(max_length=255)
    section = models.CharField(max_length=100, choices=SECTION_CHOICES)
    financial_year = models.CharField(max_length=20)  # manually entered in admin
    document = models.FileField(upload_to='annual_reports/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.financial_year} - {self.title}"

FINANCIAL_HIGHLIGHT_SECTIONS = [
    ('Summary', 'Summaries of key financial performance indicators (e.g., past 5–10 years)'),
]

class FinancialHighlights(models.Model):
    section = models.CharField(
        max_length=100,
        choices=FINANCIAL_HIGHLIGHT_SECTIONS,
        help_text="Choose the section this document belongs to."
    )
    title = models.CharField(max_length=255, help_text="Title of the financial highlight document")
    document = models.FileField(upload_to='financials/financial_highlights/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Financial Highlight"
        verbose_name_plural = "Financial Highlights"

    def __str__(self):
        return f"{self.section}: {self.title}"

ANALYST_PRESENTATION_SECTIONS = [
    ('Analyst or Institutional Meets', 'Presentations prepared for analysts or institutional investor meets'),
]

class AnalystPresentations(models.Model):
    section = models.CharField(
        max_length=100,
        choices=ANALYST_PRESENTATION_SECTIONS,
        default='Analyst or Institutional Meets',
        help_text="Choose the category this presentation belongs to."
    )
    title = models.CharField(max_length=255, help_text="Presentation title")
    document = models.FileField(upload_to='financials/analyst_presentations/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Analyst Presentation"
        verbose_name_plural = "Analyst Presentations"

    def __str__(self):
        return f"{self.section}: {self.title}"


MONITORING_REPORT_SECTIONS = [
    ('Reports detailing the utilization of issue proceeds', 'Reports detailing the utilization of issue proceeds'),
]

class MonitoringAgencyReports(models.Model):
    section = models.CharField(
        max_length=100,
        choices=MONITORING_REPORT_SECTIONS,
        help_text="Choose the section this document belongs to."
    )
    title = models.CharField(
        max_length=255,
        help_text="Monitoring Agency Report Title"
    )
    document = models.FileField(upload_to='financials/monitoring_agency_reports/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Monitoring Agency Report"
        verbose_name_plural = "Monitoring Agency Reports"

    def __str__(self):
        return f"{self.section}: {self.title}"

GENERAL_MEETING_SECTIONS = [
    ('Notices of AGM', 'Notices of Annual General Meetings (AGM)'),
    ('Notices of EGM', 'Notices of Extraordinary General Meetings (EGM)'),
    ('E-voting Information', 'E-voting Information'),
    ('Meeting Results', 'Results'),
    ('Scrutinizer Reports', 'Scrutinizer Reports'),
    ('Poll Results', 'Poll Results'),
]

class GeneralMeetingDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=GENERAL_MEETING_SECTIONS,
        default='Notices of AGM',
        help_text="Select the document category"
    )
    title = models.CharField(max_length=255, help_text="Title or description of the document")
    document = models.FileField(upload_to='general_meetings/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "General Meeting Document"
        verbose_name_plural = "General Meeting Documents"

    def __str__(self):
        return f"{self.section}: {self.title}"


class BoardMember(models.Model):
    name = models.CharField(max_length=255)
    designation = models.CharField(max_length=255)
    brief_profile = models.TextField(blank=True)
    photo = models.ImageField(upload_to='board_photos/')
    slug = models.SlugField(max_length=255, blank=True)  # NOT unique
    display_order = models.PositiveIntegerField(
        default=0,
        help_text="Lower numbers appear first on the page."
    )

    class Meta:
        ordering = ["display_order", "name"] 

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            num = 1
            # Make sure it's not blank or a duplicate within this save session
            while BoardMember.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{num}"
                num += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class OtherDirectorship(models.Model):
    board_member = models.ForeignKey(BoardMember, related_name='directorships', on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.company_name} - {self.role}"

NEWSPAPER_PUBLICATION_SECTIONS = [
    ('Financial Results', 'Financial Results'),
    ('Notices given to shareholders by advertisement', 'Notices given to shareholders by advertisement'),
    ('Others', 'Others'),
]

class NewspaperPublication(models.Model):
    section = models.CharField(
        max_length=100,
        choices=NEWSPAPER_PUBLICATION_SECTIONS,
        default='Others'
    )
    title = models.CharField(max_length=255)
    document = models.FileField(upload_to='newspaper_publications/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Newspaper Publication"
        verbose_name_plural = "Newspaper Publications"

    def __str__(self):
        return f"{self.section}: {self.title}"


from django.db import models
from django.utils.text import slugify

# ---------- KMP ----------

class KMPMember(models.Model):
    name = models.CharField(max_length=255)
    designation = models.CharField(max_length=255)
    brief_profile = models.TextField(blank=True)
    photo = models.ImageField(upload_to='kmp_photos/')
    slug = models.SlugField(max_length=255, blank=True)  # NOT unique
    display_order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first on the page.")

    class Meta:
        verbose_name = "KMP Member"
        verbose_name_plural = "KMP Members"
        ordering = ["display_order", "name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            num = 1
            while KMPMember.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{num}"
                num += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class KMPOwnership(models.Model):
    """Other ownership/interests for KMP (like OtherDirectorship for Board)."""
    kmp_member = models.ForeignKey(KMPMember, related_name='ownerships', on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["kmp_member", "display_order", "company_name"]

    def __str__(self):
        return f"{self.company_name} - {self.role}"


# ---------- SMP ----------

class SMPMember(models.Model):
    name = models.CharField(max_length=255)
    designation = models.CharField(max_length=255)
    brief_profile = models.TextField(blank=True)
    photo = models.ImageField(upload_to='smp_photos/')
    slug = models.SlugField(max_length=255, blank=True)  # NOT unique
    display_order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first on the page.")

    class Meta:
        verbose_name = "SMP Member"
        verbose_name_plural = "SMP Members"
        ordering = ["display_order", "name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            num = 1
            while SMPMember.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{num}"
                num += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class SMPOwnership(models.Model):
    """Other ownership/interests for SMP."""
    smp_member = models.ForeignKey(SMPMember, related_name='ownerships', on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["smp_member", "display_order", "company_name"]

    def __str__(self):
        return f"{self.company_name} - {self.role}"

class AnnualReturns(models.Model):
    # SECTION_CHOICES = [
    #     ('Standalone', 'Standalone'),
    #     ('Consolidated', 'Consolidated'),
    #     ('Business Responsibility Report', 'Business Responsibility Report'),
    #     ('Integrated Report', 'Integrated Report'),
    #     ('Others', 'Others'),
    # ]

    title = models.CharField(max_length=255)
    # section = models.CharField(max_length=100, choices=SECTION_CHOICES)
    financial_year = models.CharField(max_length=20)  # manually entered in admin
    document = models.FileField(upload_to='annual_reports/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.financial_year} - {self.title}"


class FinancialReports(models.Model):
    SECTION_CHOICES = [
        (' Financial Report', 'Financial Report'),
        ('Consolidated', 'Consolidated'),
        ('Business Responsibility Report', 'Business Responsibility Report'),
        ('Integrated Report', 'Integrated Report'),
        ('Others', 'Others'),
    ]

    title = models.CharField(max_length=255)
    section = models.CharField(max_length=100, choices=SECTION_CHOICES)
    financial_year = models.CharField(max_length=20)  # manually entered in admin
    document = models.FileField(upload_to='financial_reports/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.financial_year} - {self.title}"
from django.db import models


class GalleryFolder(models.Model):
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Gallery Folder"
        verbose_name_plural = "Gallery Folders"
        ordering = ["name"]

    def __str__(self):
        return self.name


class GalleryImage(models.Model):
    folder = models.ForeignKey(
        GalleryFolder,
        on_delete=models.CASCADE,
        related_name="images"
    )
    title = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to="gallery/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"
        ordering = ["-uploaded_at"]

    def __str__(self):
        return self.title if self.title else f"Image {self.id}"
#------------------------new file------------------------

from django.db import models
from django.core.validators import MinValueValidator

# ---------- Utilities ----------
def upload_to_hero(instance, filename):
    return f"hero/{filename}"

def upload_to_about(instance, filename):
    return f"about/{filename}"

def upload_to_lakshya(instance, filename):
    return f"lakshya/{filename}"

# ---------- 1) Hero Section ----------
class HeroSection(models.Model):
    is_active = models.BooleanField(default=True, help_text="Toggle to show/hide the hero section.")
    background_image = models.ImageField(upload_to=upload_to_hero, blank=True, null=True, help_text="Optional. If empty, you can still use a static fallback in template.")
    headline = models.CharField(max_length=200, default="Learnfluence Education Limited")
    subheadline = models.CharField(max_length=250, blank=True, default="Empowering Future Finance Professionals")
    badge_text = models.CharField(max_length=200, blank=True, default="Excellence in Commerce Education Since 2013")
    cta_text = models.CharField(max_length=120, blank=True, default="Explore Our Programs")
    cta_href = models.CharField(max_length=250, blank=True, default="#about")

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Section"

    def __str__(self):
        return "Hero Section Content"

# ---------- 2) About Learnfluence ----------
class AboutLearnfluence(models.Model):
    is_active = models.BooleanField(default=True)
    title = models.CharField(max_length=200, default="About Learnfluence Education")
    subtitle = models.CharField(max_length=250, blank=True, default="Empowering students with world-class commerce and finance education")

    # Up to 3 paragraphs, matching your current layout (add more if needed)
    paragraph_1 = models.TextField(blank=True, help_text="Intro paragraph about Learnfluence")
    paragraph_2 = models.TextField(blank=True, help_text="Integrated programs paragraph")
    paragraph_3 = models.TextField(blank=True, help_text="Learning modes paragraph")

    class Meta:
        verbose_name = "About Learnfluence Section"
        verbose_name_plural = "About Learnfluence Section"

    def __str__(self):
        return "About Learnfluence Content"

class CourseItem(models.Model):
    """Items for the scrolling marquee."""
    about_section = models.ForeignKey(AboutLearnfluence, on_delete=models.CASCADE, related_name="courses")
    title = models.CharField(max_length=120)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return self.title


from django.core.validators import MinValueValidator
from django.db import models

# helpers like upload_to_lakshya should be defined above these models

class LeadershipMember(models.Model):
    about_lakshya = models.ForeignKey(
        'AboutLakshya',                # <- string reference fixes the NameError
        on_delete=models.CASCADE,
        related_name='leaders'
    )
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=160, blank=True)
    photo = models.ImageField(upload_to=upload_to_lakshya, blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'id']

    def __str__(self):
        return f"{self.name} ({self.role})"

# ---------- 3) About Lakshya ----------
class AboutLakshya(models.Model):
    is_active = models.BooleanField(default=True)
    title = models.CharField(max_length=220, default="About Indian Institute of Commerce Lakshya")
    subtitle = models.CharField(max_length=250, blank=True, default="A legacy of excellence in commerce education")

    body = models.TextField(
        blank=True,           # allow empty in forms/admin
        null=True,            # allow NULL in DB
        help_text="Main text content for Lakshya section."
    )
    button_text = models.CharField(max_length=120, blank=True, default="Explore Lakshya")
    button_href = models.CharField(max_length=300, blank=True, default="https://lakshyacommerce.com/")

    ambassador_image = models.ImageField(
        upload_to=upload_to_lakshya, blank=True, null=True,
        help_text="Right-side ambassador/brand image."
    )
    ambassador_alt = models.CharField(max_length=200, blank=True, default="Brand Ambassador")

    # Leadership (single)
    leader_name = models.CharField(max_length=150, blank=True, default="", help_text="Name of the leader")
    leader_designation = models.CharField(max_length=150, blank=True, default="", help_text="Designation of the leader")
    leader_message = models.TextField(blank=True, help_text="Message from the leader")
    leader_photo = models.ImageField(upload_to=upload_to_lakshya, blank=True, null=True, help_text="Photo of the leader")
    leader_photo_alt = models.CharField(max_length=200, blank=True, default="Leader Photo")

    # Business Overview
    business_overview = models.TextField(blank=True, help_text="Business overview content for Lakshya section")

    # NEW: show/hide the “Our Leadership” cards grid
    show_leadership_grid = models.BooleanField(
        default=True,
        help_text="Toggle visibility of the 'Our Leadership' cards section."
    )

    class Meta:
        verbose_name = "About Lakshya Section"
        verbose_name_plural = "About Lakshya Section"

    def __str__(self):
        return "About Lakshya Content"


#------------------------stories----------------------

from django.db import models

class StorySection(models.Model):
    PLACE_CHOICES = [
        ('left', 'Left'),
        ('right', 'Right'),
        ('center', 'Center'),
    ]

    # purely for ordering the seven sections top-to-bottom on the page
    display_order = models.PositiveIntegerField(
        unique=True,
        help_text="Order on page (1-7). This is NOT alignment; it only decides vertical order."
    )

    # optional fields
    heading = models.CharField(max_length=255, blank=True, null=True)
    subheading = models.CharField(max_length=255, blank=True, null=True)
    content = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="stories/", blank=True, null=True)

    # placement inside the section
    content_place = models.CharField(
        max_length=6, choices=PLACE_CHOICES, blank=True, null=True,
        help_text="Where the CONTENT block sits within the section (left/right/center)."
    )
    image_place = models.CharField(
        max_length=6, choices=PLACE_CHOICES, blank=True, null=True,
        help_text="Where the IMAGE block sits within the section (left/right/center)."
    )

    class Meta:
        ordering = ['display_order']
        verbose_name = "Our Stories - Section"
        verbose_name_plural = "Our Stories - Sections"

    def __str__(self):
        return f"Our Stories - Section {self.display_order}"


from django.db import models
from django.utils import timezone

class ContactSubmission(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    submitted_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} <{self.email}> - {self.subject}"

# app: investor (adjust if different) → investor/models.py
import re
from django.core.exceptions import ValidationError
from django.db import models

YOUTUBE_ID_RE = re.compile(
    r"(?:youtu\.be/|youtube\.com/(?:watch\?v=|embed/|v/|shorts/))([A-Za-z0-9_\-]{11})"
)

def extract_youtube_id(url: str) -> str | None:
    if not url:
        return None
    m = YOUTUBE_ID_RE.search(url)
    if m:
        return m.group(1)
    return None

class StoryVideo(models.Model):
    title = models.CharField(max_length=200)
    youtube_url = models.URLField("YouTube URL")
    # Optional: custom thumbnail (overrides auto)
    thumbnail = models.ImageField(upload_to="story_videos/", blank=True, null=True)

    # Optional niceties
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Lower shows first")
    published_at = models.DateField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-published_at", "-created_at"]

    def __str__(self):
        return self.title

    def clean(self):
        if not extract_youtube_id(self.youtube_url):
            raise ValidationError({"youtube_url": "Please enter a valid YouTube link."})

    @property
    def youtube_id(self) -> str:
        return extract_youtube_id(self.youtube_url)

    @property
    def auto_thumb_maxres(self) -> str:
        # Often exists; we’ll fallback in the template if it 404s
        return f"https://img.youtube.com/vi/{self.youtube_id}/maxresdefault.jpg"

    @property
    def auto_thumb_hq(self) -> str:
        return f"https://img.youtube.com/vi/{self.youtube_id}/hqdefault.jpg"

    @property
    def chosen_thumb(self) -> str:
        # Prefer admin-uploaded thumbnail
        if self.thumbnail:
            try:
                return self.thumbnail.url
            except Exception:
                pass
        return self.auto_thumb_maxres


from django.db import models

class NewsArticle(models.Model):
    title = models.CharField(max_length=255, blank=True, null=True)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to="news_articles/", blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    link_url = models.URLField(blank=True, null=True)
    link_text = models.CharField(max_length=100, blank=True, null=True)

    # Toggles
    is_active = models.BooleanField(
        default=True,
        help_text="Uncheck this to hide the entire News & Article section on the homepage."
    )
    is_featured = models.BooleanField(
        default=True,
        help_text="If multiple active items exist, the newest featured one is preferred."
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "News & Article"
        verbose_name_plural = "News & Articles"
        ordering = ["-is_featured", "-created_at"]

    def __str__(self):
        return self.title or "Untitled News Article"


from django.db import models
from django.utils.text import slugify


class GroupCompany(models.Model):
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Group Company"
        verbose_name_plural = "Group Companies"

    def __str__(self):
        # Ensures templates like {{ company }} output only the name
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class GroupFinancialReport(models.Model):
    SECTION_CHOICES = [
        ('Financial Report', 'Financial Report'),
        ('Consolidated', 'Consolidated'),
        ('Business Responsibility Report', 'Business Responsibility Report'),
        ('Integrated Report', 'Integrated Report'),
        ('Others', 'Others'),
    ]

    title = models.CharField(max_length=255)
    section = models.CharField(max_length=100, choices=SECTION_CHOICES)
    financial_year = models.CharField(max_length=20)  # manually entered in admin
    group_company = models.ForeignKey(
        GroupCompany,
        on_delete=models.PROTECT,
        related_name="financial_reports",
    )
    document = models.FileField(upload_to='group_financial_reports/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]
        verbose_name = "Group Financial Report"
        verbose_name_plural = "Group Financial Reports"

    def __str__(self):
        # Explicitly use the company name so any {{ report }} or {{ report.group_company }}
        # resolves to the clean company name string (no extra object text).
        return f"{self.financial_year} - {self.title} ({self.group_company.name})"

    @property
    def company_name(self):
        # Handy for templates: {{ report.company_name }}
        return self.group_company.name

class MaterialCreditorDocument(models.Model):
    title = models.CharField(max_length=255)
    document = models.FileField(upload_to="material_creditors/")
    is_active = models.BooleanField(default=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]
        verbose_name = "Material Creditor Document"
        verbose_name_plural = "Material Creditor Documents"

    def __str__(self):
        return self.title


INDUSTRY_REPORT_SECTIONS = [
    ('Industry Report', 'Industry Report'),
    
]

class IndustryReportDocument(models.Model):
    section = models.CharField(
        max_length=100,
        choices=INDUSTRY_REPORT_SECTIONS,
        default='Industry Report',
        help_text="Select whether this is an Industry Report or a Sub Report."
    )
    title = models.CharField(max_length=255, help_text="Title or description of the report")
    document = models.FileField(upload_to='industry/reports/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Industry Report Document"
        verbose_name_plural = "Industry Report Documents"
        ordering = ["-uploaded_at"]

    def __str__(self):
        return f"{self.section}: {self.title}"


class CompanyOfferDocument(models.Model):
    title = models.CharField(max_length=255, help_text="Document title or description")
    document = models.FileField(upload_to="financials/company_offer_documents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Company Offer Document"
        verbose_name_plural = "Company Offer Documents"
        ordering = ["-uploaded_at", "title"]

    def __str__(self):
        return self.title


from django.db import models
from django.core.validators import FileExtensionValidator

IPO_AV_SECTION_CHOICES = [
    ("DRHP", "DRHP"),
    ("RHP", "RHP"),
]

LANGUAGE_CHOICES = [
    ("EN", "English"),
    ("HI", "Hindi"),
]

class IPOAudioVisualVideo(models.Model):
    """
    Videos for the IPO – Audio Visual page, split by section (DRHP/RHP) and language (EN/HI).
    Upload real video files (mp4/webm/ogg/mov) plus optional poster image.
    """
    title = models.CharField(max_length=255)

    section = models.CharField(
        max_length=10, choices=IPO_AV_SECTION_CHOICES, default="DRHP", db_index=True
    )
    language = models.CharField(
        max_length=2, choices=LANGUAGE_CHOICES, default="EN", db_index=True
    )

    video = models.FileField(
        upload_to="ipo_av/videos/",
        validators=[FileExtensionValidator(
            allowed_extensions=["mp4", "webm", "ogg", "mov", "m4v"]
        )],
        help_text="Upload a video file (mp4/webm/ogg/mov)."
    )
    poster = models.ImageField(
        upload_to="ipo_av/posters/", blank=True, null=True,
        help_text="Optional poster/thumbnail image shown before play."
    )

    # (optional) captions
    captions_vtt = models.FileField(
        upload_to="ipo_av/captions/", blank=True, null=True,
        validators=[FileExtensionValidator(allowed_extensions=["vtt"])],
        help_text="Optional WebVTT captions/subtitles."
    )

    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0, help_text="Lower shows first")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["section", "language", "sort_order", "-uploaded_at"]
        verbose_name = "IPO – Audio Visual Video"
        verbose_name_plural = "IPO – Audio Visual Videos"
        indexes = [
            models.Index(fields=["section", "language", "is_active"]),
        ]

    def __str__(self):
        return f"{self.get_section_display()} {self.get_language_display()} — {self.title}"
