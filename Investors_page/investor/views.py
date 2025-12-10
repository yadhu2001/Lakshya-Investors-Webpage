from django.shortcuts import render,get_object_or_404
from django.utils import timezone
from collections import defaultdict
from itertools import chain
from operator import attrgetter
from .models import MemorandumAndArticles
from .models import MediaAgreementsDocument
from .models import PublicDepositsCircular
from .models import QuarterlyResultsDocument, QUARTER_CHOICES, QUARTERLY_SECTIONS
from .models import PressReleaseDocument
from .models import CorporateActionDocument
from .models import MemorandumAndArticles, MediaAgreementsDocument, PublicDepositsCircular
from .models import AnalystMeetDocument
from .models import NoticesOfMeetingDocument
from .models import ChangesInNameDocument
from .models import StockExchangeDisclosureDocument
from .models import SubsistingAgreementDocument
from .models import CreditRatingDocument
from .models import StatementsDeviationDocument
from .models import OfferDocument
from .models import PreferentialIssueCertificate
from .models import QIBPlacementDocument
from .models import StatutoryFilingDocument
from .models import SECFilingsDocument
from .models import ShareholdingPatternDocument
from .models import PostalBallotDocument
from .models import UnclaimedDividendDocument
from .models import InvestorGrievanceDocument
from .models import RTADetailsDocument
from .models import MandatoryRTADocument
from .models import EmployeeBenefitSchemeDocument
from .models import OnlineDisputeResolutionDocument
from .models import CommitteeCompositionDocument
from .models import TermsAppointmentDocument
from .models import CodeOfConductDocument
from .models import FamiliarizationProgramDocument
from .models import VigilMechanismDocument
from .models import PoliciesDocument
from .models import SecretarialComplianceDocument
from .models import CorporateGovernanceReport
from .models import AnnualReports
from .models import FinancialHighlights
from .models import AnalystPresentations
from .models import MonitoringAgencyReports
from .models import GeneralMeetingDocument
from .models import NewspaperPublication
from .models import AnnualReports
from .models import BoardMember
from .models import BoardMember, KMPMember, SMPMember
from .models import AnnualReturns
from django.http import FileResponse
from .models import FinancialReports
from .models import GalleryImage
from .models import HeroSection, AboutLearnfluence, AboutLakshya, GalleryImage



def home(request):
    """
    Home page: dynamic sections
    1) HeroSection
    2) AboutLearnfluence (+ courses via related_name 'courses')
    3) AboutLakshya (+ leaders via related_name 'leaders')
    Plus newest 3 active gallery images.
    """
    hero = HeroSection.objects.first()
    about_learnfluence = AboutLearnfluence.objects.prefetch_related("courses").first()
    about_lakshya = AboutLakshya.objects.prefetch_related("leaders").first()

    courses = []
    if about_learnfluence and getattr(about_learnfluence, "is_active", True):
        courses = [c for c in about_learnfluence.courses.all() if getattr(c, "is_active", True)]

    leaders = []
    if about_lakshya and getattr(about_lakshya, "is_active", True):
        leaders = [m for m in about_lakshya.leaders.all() if getattr(m, "is_active", True)]

    # newest 3 active images across all folders
    gallery_preview = GalleryImage.objects.filter(is_active=True).order_by("-uploaded_at")[:3]

    return render(request, "investor/home.html", {
        "hero": hero if (hero and getattr(hero, "is_active", True)) else None,
        "about_learnfluence": about_learnfluence if (about_learnfluence and getattr(about_learnfluence, "is_active", True)) else None,
        "courses": courses,
        "about_lakshya": about_lakshya if (about_lakshya and getattr(about_lakshya, "is_active", True)) else None,
        "leaders": leaders,
        "gallery_preview": gallery_preview,
    })

    return render(request, 'investor/home.html')

def comprehensive_business(request):
    return render(request, 'investor/Comprehensive Description of Business Operations.html')

def memorandum_and_articles(request):
    documents = MemorandumAndArticles.objects.all().order_by('title', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.title].append(doc)
    return render(request, 'investor/Memorandum of Association (MoA) and Articles of Association (AoA).html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Memorandum of Association (MoA) and Articles of Association (AoA)',
    })

def agreements_with_media_companies(request):
    documents = MediaAgreementsDocument.objects.all().order_by('title', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.title].append(doc)
    return render(request, 'investor/Agreements with Media Companies.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Agreements with Media Companies',
    })

def circular_for_public_deposits(request):
    documents = PublicDepositsCircular.objects.all().order_by('title', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.title].append(doc)
    return render(request, 'investor/Circular or Advertisement for Public Deposits.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Circular or Advertisement for Public Deposits',
    })



def investor_contacts(request):
    """
    View for Contact Us / Investor Contacts page.
    """
    context = {
        'page_title': "Contact Us / Investor Contacts",
        # add more context if needed
    }
    return render(request, 'investor/Investor_contacts.html', context)
    
def quarterly_results(request):
    selected_year = request.GET.get('year')
    selected_quarter = request.GET.get('quarter')

    financial_years = QuarterlyResultsDocument.objects.values_list('year', flat=True).distinct()
    quarters = QUARTER_CHOICES

    docs = QuarterlyResultsDocument.objects.all()
    if selected_year:
        docs = docs.filter(year=selected_year)
    if selected_quarter:
        docs = docs.filter(quarter=selected_quarter)

    grouped_docs = {}
    for doc in docs:
        grouped_docs.setdefault(doc.section, []).append(doc)

    context = {
        'financial_years': financial_years,
        'quarters': quarters,
        'selected_year': selected_year,
        'selected_quarter': selected_quarter,
        'grouped_docs': grouped_docs,
    }
    return render(request, 'investor/quarterly_results.html', context)

    
def investor_calendar(request):
    return render(request, 'investor/investor_calendar.html')


def press_releases(request):
    documents = PressReleaseDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/press_releases.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Press Releases',
    })

def corporate_actions(request):
    documents = CorporateActionDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/corporate_actions.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Corporate Actions',
    })

def schedule_of_analyst_meets(request):
    now = timezone.now().date()

    upcoming = AnalystMeetDocument.objects.filter(
        event_date__gte=now
    ).order_by('event_date')

    previous = AnalystMeetDocument.objects.filter(
        event_date__lt=now
    ).order_by('-event_date')

    from collections import defaultdict

    upcoming_grouped = defaultdict(list)
    previous_grouped = defaultdict(list)

    for doc in upcoming:
        upcoming_grouped[doc.section].append(doc)

    for doc in previous:
        previous_grouped[doc.section].append(doc)

    return render(request, 'investor/Schedule of Analyst_or_Institutional Investor Meets.html', {
        'page_title': 'Schedule of Analyst/Institutional Investor Meets',
        'upcoming_grouped': dict(upcoming_grouped),
        'previous_grouped': dict(previous_grouped),
    })

def notices_of_meetings(request):
    documents = NoticesOfMeetingDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/notices_of_meetings.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Notices of Meetings',
    })

def name_changes(request):
    documents = ChangesInNameDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/changes_in_name.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Changes in Name',
    })

def stock_exchange_disclosures(request):
    documents = StockExchangeDisclosureDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/stock_exchange_disclosures.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Stock Exchange Disclosures (Reg 30)',
    })

def subsisting_agreements(request):
    documents = SubsistingAgreementDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/subsisting_agreements.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Subsisting Agreements (Reg 30A)',
    })

def credit_ratings(request):
    documents = CreditRatingDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/credit_ratings.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Credit Ratings',
    })

def statements_deviation_variation(request):
    documents = StatementsDeviationDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/statements_deviation_variation.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Statements of Deviation/Variation',
    })

def offer_documents(request):
    documents = OfferDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/offer_documents.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Offer Documents (IPO related)',
    })

def preferential_issue_certificates(request):
    documents = PreferentialIssueCertificate.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/preferential_issue_certificates.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Preferential Issue Certificates / Valuation Reports',
    })


def qib_placement_documents(request):
    documents = QIBPlacementDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/qib_placement_documents.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'QIB Placement Documents',
    })

def statutory_filings(request):
    documents = StatutoryFilingDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/statutory_filings.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Statutory Filings',
    })

def sec_filings(request):
    documents = SECFilingsDocument.objects.all().order_by('section', '-uploaded_at')
    from collections import defaultdict
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/sec_filings.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'SEC Filings',
    })

def shareholding_pattern(request):
    documents = ShareholdingPatternDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/shareholding_pattern.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Shareholding Pattern',
    })


def postal_ballot(request):
    documents = PostalBallotDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/postal_ballot.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Postal Ballot',
    })


def unclaimed_dividend(request):
    documents = UnclaimedDividendDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/unclaimed_dividend.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Unclaimed Dividend & Shares',
        'show_unclaimed': True, 
    })

def investor_grievance_redressal(request):
    documents = InvestorGrievanceDocument.objects.all().order_by('section', '-uploaded_at')
    from collections import defaultdict
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/investor_grievance_redressal.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Investor Grievance Redressal',
    })

def registrar_transfer_agent(request):
    documents = RTADetailsDocument.objects.all().order_by('section', '-uploaded_at')
    from collections import defaultdict
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/Registrar & Transfer Agent (RTA) Details.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Registrar & Transfer Agent (RTA) Details',
    })



def mandatory_documents_for_rta(request):
    documents = MandatoryRTADocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/mandatory_documents_for_rta.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Mandatory Documents for RTA',
    })

def employee_benefit_schemes(request):
    documents = EmployeeBenefitSchemeDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/employee_benefit_schemes.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Employee Benefit Schemes',
    })


def online_dispute_resolution(request):
    documents = OnlineDisputeResolutionDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/online_dispute_resolution.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Online Dispute Resolution (ODR) Mechanism',
    })

def committee_composition(request):
    # order by section first, then by display_order (manual order you enter)
    documents = CommitteeCompositionDocument.objects.all().order_by('section', 'display_order')

    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/committee_composition.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Committee Composition',
    })


def terms_appointment_directors(request):
    documents = TermsAppointmentDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/terms_appointment_directors.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Terms of Appointment of Independent Directors',
    })

def code_of_conduct(request):
    documents = CodeOfConductDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/code_of_conduct.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Code of Conduct',
    })

def familiarization_programs(request):
    documents = FamiliarizationProgramDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/familiarization_programs.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Familiarization Programs for Independent Directors',
    })


def vigil_mechanism_whistle_policy(request):
    documents = VigilMechanismDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/vigilmechanismorwhistleblowerpolicy.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Vigil Mechanism / Whistle Blower Policy',
    })


def policies(request):
    documents = PoliciesDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/policies.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Policies',
    })


def secretarial_compliance_report(request):
    documents = SecretarialComplianceDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/secretarial_compliance_report.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Secretarial Compliance Report',
    })

def corporate_governance_reports(request):
    documents = CorporateGovernanceReport.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/corporate_governance_reports.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Corporate Governance Reports',
    })


def financial_highlights(request):
    documents = FinancialHighlights.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/FinancialHighlights.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Financial Highlights',
    })


def analyst_presentations(request):
    documents = AnalystPresentations.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/AnalystPresentations.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Analyst Presentations',
    })


def monitoring_agency_reports(request):
    documents = MonitoringAgencyReports.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)
    return render(request, 'investor/MonitoringAgencyReports.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Monitoring Agency Reports',
    })


###########
def about_us(request):
    return render(request, 'investor/about_us.html')

def general_meetings(request):
    documents = GeneralMeetingDocument.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/general_meetings.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'General Meetings',
    })


def annual_reports(request):
    selected_year = request.GET.get('year')
    all_years = AnnualReports.objects.values_list('financial_year', flat=True).distinct().order_by('-financial_year')

    if selected_year:
        reports = AnnualReports.objects.filter(financial_year=selected_year).order_by('section', '-uploaded_at')
    else:
        reports = AnnualReports.objects.none()

    grouped_docs = {}
    for report in reports:
        grouped_docs.setdefault(report.section, []).append(report)

    return render(request, 'investor/AnnualReports.html', {
        'page_title': 'Annual Reports',
        'grouped_docs': grouped_docs,
        'financial_years': all_years,
        'selected_year': selected_year,
    })

def board_of_directors(request):
    members = BoardMember.objects.all()
    return render(request, 'investor/board_of_directors.html', {'members': members})

def board_member_detail(request, slug):
    member = get_object_or_404(BoardMember, slug=slug)
    return render(request, 'investor/board_member_detail.html', {'member': member})

def contact_us(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # You can save this to DB, or send an email

    return render(request, 'investor/contact_us.html')

from django.shortcuts import render
from .models import (
    GroupCompany,
    MaterialCreditorDocument,
    IPOAudioVisualVideo,
    CompanyOfferDocument,
)

def investors(request):
    group_companies = GroupCompany.objects.filter(is_active=True).order_by('name')
    material_docs = MaterialCreditorDocument.objects.filter(is_active=True).order_by('-uploaded_at')

    av_qs = IPOAudioVisualVideo.objects.filter(is_active=True)
    context = {
        "group_companies": group_companies,
        "material_creditor_docs": material_docs,
        "offer_documents": CompanyOfferDocument.objects.all(),

        # booleans used by the IPO – Audio Visual accordion
        "show_ipo_av": av_qs.exists(),
        "show_ipo_av_drhp": av_qs.filter(section="DRHP").exists(),
        "show_ipo_av_rhp": av_qs.filter(section="RHP").exists(),
    }

    return render(request, "investor/investors.html", context)


def financials_and_reports(request):
    return render(request, 'investor/financials_and_reports.html')


def corporate_governance(request):
    documents = CorporateGovernanceReport.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/corporate_governance.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Corporate Governance',
    })
def financial_information(request):
    return render(request, 'investor/financial_information.html')
def investor_contact(request):
    return render(request, 'investor/investor_contact')
def financial_information(request):
    return render(request, 'investor/financial_information')
def financial_information(request):
    return render(request, 'investor/financial_information')
def financial_information(request):
    return render(request, 'investor/financial_information')
from collections import defaultdict
from .models import SubsistingAgreementDocument

def investor_information(request):
    context = {
        'show_subsisting_agreements': SubsistingAgreementDocument.objects.exists(),
        'show_newspaper_publications': NewspaperPublication.objects.exists(),  # ✅ must match
    }
    return render(request, 'investor/investor_information.html', context)

from django.shortcuts import render

def announcements_view(request):
    announcements = Announcement.objects.order_by('-date')
    context_data = [
        {
            'id': ann.id,
            'date': ann.date.strftime("%d %B, %Y"),
            'title': ann.title,
            'type': ann.type,
        } for ann in announcements
    ]
    return render(request, 'announcements.html', {
        'announcements': context_data
    })


def newspaper_publications(request):
    documents = NewspaperPublication.objects.all().order_by('section', '-uploaded_at')
    grouped_docs = defaultdict(list)
    for doc in documents:
        grouped_docs[doc.section].append(doc)

    return render(request, 'investor/newspaper_publications.html', {
        'grouped_docs': dict(grouped_docs),
        'page_title': 'Newspaper Publications',
    })


from django.shortcuts import render
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from investor.models import (
    GeneralMeetingDocument,
    CorporateGovernanceReport,
    MonitoringAgencyReports,
    PressReleaseDocument
)
from itertools import chain
from operator import attrgetter
from datetime import datetime

def get_fin_years(qs):
    return set(doc.uploaded_at.year for doc in qs if doc.uploaded_at)

def announcements_view(request):
    category = request.GET.get('category', 'all')  # Default to 'all' to show all PDFs
    year = request.GET.get('year', 'all')

    # Fetch all document types
    general = GeneralMeetingDocument.objects.all()
    corp = CorporateGovernanceReport.objects.all()
    monitor = MonitoringAgencyReports.objects.all()
    press = PressReleaseDocument.objects.all()

    # Filter by financial year (using uploaded_at)
    if year != 'all':
        try:
            year_int = int(year)
            year_start = datetime.strptime(f'{year_int}-04-01', '%Y-%m-%d')
            year_end = datetime.strptime(f'{year_int+1}-03-31', '%Y-%m-%d')
            general = general.filter(uploaded_at__range=(year_start, year_end))
            corp = corp.filter(uploaded_at__range=(year_start, year_end))
            monitor = monitor.filter(uploaded_at__range=(year_start, year_end))
            press = press.filter(uploaded_at__range=(year_start, year_end))
        except ValueError:
            pass  # Fallback: no filtering

    # Combine all documents based on category
    if category == 'all':
        combined = sorted(
            chain(general, corp, monitor, press),
            key=attrgetter('uploaded_at'),
            reverse=True
        )
    else:
        category_map = {
            'general_meeting': general,
            'corporate_governance': corp,
            'monitoring_agency': monitor,
            'press_release': press,
        }
        combined = category_map.get(category, [])

    # Pagination
    paginator = Paginator(combined, 6)  # Show 6 items per page
    page = request.GET.get('page')
    try:
        announcements = paginator.page(page)
    except PageNotAnInteger:
        announcements = paginator.page(1)
    except EmptyPage:
        announcements = paginator.page(paginator.num_pages)

    # Get all distinct years across all categories
    all_years = sorted(
        set(
            get_fin_years(GeneralMeetingDocument.objects.all()) |
            get_fin_years(CorporateGovernanceReport.objects.all()) |
            get_fin_years(MonitoringAgencyReports.objects.all()) |
            get_fin_years(PressReleaseDocument.objects.all())
        ),
        reverse=True
    )

    return render(request, 'investor/announcements.html', {
        'announcements': announcements,
        'selected_category': category,
        'selected_year': year,
        'years': all_years,
    })

# --- KMP ---
def kmp_members(request):
    members = KMPMember.objects.all()  # ordered by Meta
    return render(request, 'investor/kmp.html', {
        'page_title': 'Key Managerial Personnel (KMP)',
        'members': members,
    })

def kmp_member_detail(request, slug):
    member = get_object_or_404(KMPMember, slug=slug)
    ownerships = member.ownerships.all().order_by('display_order', 'company_name')
    return render(request, 'investor/kmp_member_detail.html', {
        'member': member,
        'ownerships': ownerships,
    })


# --- SMP ---
def smp_members(request):
    members = SMPMember.objects.all()
    return render(request, 'investor/smp.html', {
        'page_title': 'Senior Management Personnel (SMP)',
        'members': members,
    })

def smp_member_detail(request, slug):
    member = get_object_or_404(SMPMember, slug=slug)
    ownerships = member.ownerships.all().order_by('display_order', 'company_name')
    return render(request, 'investor/smp_member_detail.html', {
        'member': member,
        'ownerships': ownerships,
    })

def annual_returns(request):
    selected_year = request.GET.get('year')
    all_years = (
        AnnualReturns.objects.values_list('financial_year', flat=True)
        .distinct()
        .order_by('-financial_year')
    )

    if selected_year:
        returns = AnnualReturns.objects.filter(financial_year=selected_year).order_by('-uploaded_at')
    else:
        returns = AnnualReturns.objects.none()

    return render(request, 'investor/AnnualReturns.html', {
        'page_title': 'Annual Returns',
        'returns': returns,
        'financial_years': all_years,
        'selected_year': selected_year,
    })


def annual_return_download(request, pk):
    report = get_object_or_404(AnnualReturns, pk=pk)
    return FileResponse(
        report.document.open("rb"),
        as_attachment=True,
        filename=report.document.name.split("/")[-1],
    )

def financial_reports(request):
    selected_year = request.GET.get('year')
    all_years = (
        FinancialReports.objects.values_list('financial_year', flat=True)
        .distinct()
        .order_by('-financial_year')
    )

    if selected_year:
        reports = FinancialReports.objects.filter(
            financial_year=selected_year
        ).order_by('section', '-uploaded_at')
    else:
        reports = FinancialReports.objects.none()

    grouped_docs = {}
    for report in reports:
        grouped_docs.setdefault(report.section, []).append(report)

    return render(request, 'investor/FinancialReports.html', {
        'page_title': 'Financial Reports',
        'grouped_docs': grouped_docs,
        'financial_years': all_years,
        'selected_year': selected_year,
    })

from .models import GalleryFolder

def gallery_view(request):
    folders = GalleryFolder.objects.prefetch_related("images").all()
    return render(request, "investor/gallery.html", {"folders": folders})

def corporate_governance(request):
    """
    Renders the standalone Corporate Governance page.
    """
    context = {
        # Context flags to control which links show up
        "show_committee": True,
        "show_appointment": True,
        "show_familiarization": True,
        "show_codeofconduct": True,
        "show_vigil": True,
        "show_secretarial": True,
        "show_corp_gov_report": True,
    }
    return render(request, "investor/Corporate_governance.html", context)


#----------stories------------

from django.shortcuts import render
from .models import StorySection

def our_stories(request):
    sections = StorySection.objects.all()
    return render(request, "investor/our_stories.html", {"sections": sections})


from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import ContactSubmission

@require_http_methods(["GET", "POST"])
def contact_us(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        errors = {}
        if not name:
            errors["name"] = ["This field is required."]
        if not email:
            errors["email"] = ["This field is required."]
        if not subject:
            errors["subject"] = ["This field is required."]
        if not message:
            errors["message"] = ["This field is required."]

        if errors:
            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                return JsonResponse({"success": False, "errors": errors}, status=400)
            return render(request, "investor/contact_us.html", {"errors": errors})

        # Save submission
        ContactSubmission.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message,
        )

        # AJAX response
        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            return JsonResponse({"success": True})

        # fallback (non-AJAX form submit)
        return render(request, "investor/contact_us.html", {"success": True})

    # GET request
    return render(request, "investor/contact_us.html")

# investors_page/investor/views.py
from django.shortcuts import render
# adjust these imports to match your app structure
from .models import StoryVideo, StorySection  # StorySection already exists in your admin

def our_stories(request):
    # If your StorySection has fields like is_active/order, keep the filters/order_by;
    # otherwise, simplify to StorySection.objects.all().order_by('id')
    sections = StorySection.objects.all().order_by('id')

    # Videos for the YouTube strip (only active ones; order is optional)
    videos = StoryVideo.objects.filter(is_active=True).order_by('order', '-published_at', '-created_at')

    return render(request, "investor/our_stories.html", {
        "sections": sections,
        "videos": videos,
    })

from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, DetailView
from django.http import FileResponse, Http404
from .models import GroupFinancialReport, GroupCompany


class GroupFinancialReportListView(ListView):
    model = GroupFinancialReport
    template_name = "investor/group_report_list.html"
    context_object_name = "reports"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset().select_related("group_company")
        company_slug = self.request.GET.get("company")
        if company_slug:
            qs = qs.filter(group_company__slug=company_slug)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["companies"] = GroupCompany.objects.filter(is_active=True)
        return ctx


class GroupFinancialReportDetailView(DetailView):
    model = GroupFinancialReport
    template_name = "investor/group_report_detail.html"
    context_object_name = "report"


def group_financial_report_download(request, pk):
    report = get_object_or_404(GroupFinancialReport, pk=pk)
    if not report.document:
        raise Http404("File not found")
    return FileResponse(
        report.document.open("rb"),
        as_attachment=True,
        filename=report.document.name.split("/")[-1],
    )


from django.http import FileResponse, Http404
from django.shortcuts import render, get_object_or_404
from .models import MaterialCreditorDocument

def material_creditors(request):
    """List of Material Creditors — shows title + open + download."""
    docs = MaterialCreditorDocument.objects.filter(is_active=True).order_by("-uploaded_at")
    return render(request, "investor/material_creditors.html", {
        "page_title": "List of Material Creditors",
        "docs": docs,
    })

def material_creditor_download(request, pk: int):
    """Force file download for a specific creditor document."""
    doc = get_object_or_404(MaterialCreditorDocument, pk=pk, is_active=True)
    if not doc.document:
        raise Http404("File not found")
    return FileResponse(
        doc.document.open("rb"),
        as_attachment=True,
        filename=doc.document.name.split("/")[-1],
    )

# investor/views.py
from collections import OrderedDict
from django.shortcuts import render
from .models import IndustryReportDocument, INDUSTRY_REPORT_SECTIONS

def industry_report_list(request):
    # Fetch all docs, ordered so grouping is stable and titles look nice
    docs = IndustryReportDocument.objects.order_by("section", "-uploaded_at", "title")

    # Preserve the order of your CHOICES and show their human labels
    choice_label = dict(INDUSTRY_REPORT_SECTIONS)
    grouped = OrderedDict((label, []) for _, label in INDUSTRY_REPORT_SECTIONS)

    for d in docs:
        label = choice_label.get(d.section, d.section)
        grouped.setdefault(label, []).append(d)

    context = {
        "page_title": "Industry Reports",
        "grouped_docs": grouped,  # used by the provided template
    }
    return render(request, "investor/industryreportdocument.html", context)


from django.shortcuts import render
from .models import CompanyOfferDocument

def company_offer_documents_list(request):
    docs = CompanyOfferDocument.objects.all()
    return render(
        request,
        "investor/companyofferdocument.html",   # template name mirrors model
        {
            "page_title": "Draft Red Herring Prospectus(DRHP)",     # front-end label
            "docs": docs,
        },
    )



# investor/views.py
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import IPOAudioVisualVideo

CONSENT_COOKIE_NAME = "ipo_av_ok"
CONSENT_MAX_AGE = 60 * 60 * 24 * 365  # 1 year

def _no_store(resp: HttpResponse) -> HttpResponse:
    """Prevent caching of the disclaimer page (better back-button behavior)."""
    resp["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    resp["Pragma"] = "no-cache"
    resp["Expires"] = "0"
    return resp

def ipo_audio_visual(request):
    """Main IPO AV page (requires accepted disclaimer)."""
    if request.COOKIES.get(CONSENT_COOKIE_NAME) != "1":
        return redirect("ipo_audio_visual_gate")

    # ✅ your improvement: only active rows that actually have a video
    base_qs = (
        IPOAudioVisualVideo.objects
        .filter(is_active=True)
        .exclude(video__isnull=True)
        .exclude(video="")
    )

    grouped = {
        "DRHP": {
            "EN": list(base_qs.filter(section="DRHP", language="EN")),
            "HI": list(base_qs.filter(section="DRHP", language="HI")),
        },
        "RHP": {
            "EN": list(base_qs.filter(section="RHP", language="EN")),
            "HI": list(base_qs.filter(section="RHP", language="HI")),
        },
    }
    return render(request, "investor/ipo_audio_visual.html", {"grouped": grouped})

def ipo_audio_visual_gate(request):
    """
    Disclaimer page:
    - If already accepted, go to Investors (so backspace from video won’t return here).
    - POST sets cookie and redirects to the video page.
    """
    if request.COOKIES.get(CONSENT_COOKIE_NAME) == "1":
        return redirect("investors")

    if request.method == "POST":
        resp = redirect("ipo_audio_visual")
        resp.set_cookie(
            CONSENT_COOKIE_NAME,
            "1",
            max_age=CONSENT_MAX_AGE,
            samesite="Lax",
            secure=True,   # True since you're on HTTPS
            httponly=False
        )
        return resp

    return _no_store(render(request, "investor/ipo_audio_visual_gate.html"))
