from .models import (
    QuarterlyResultsDocument, AnnualReports, FinancialHighlights,
    AnalystPresentations, MonitoringAgencyReports,
    CommitteeCompositionDocument, TermsAppointmentDocument, CodeOfConductDocument,
    FamiliarizationProgramDocument, VigilMechanismDocument, PoliciesDocument, SecretarialComplianceDocument,
    CorporateGovernanceReport, ShareholdingPatternDocument, PostalBallotDocument,
    InvestorGrievanceDocument, RTADetailsDocument, MandatoryRTADocument, EmployeeBenefitSchemeDocument,
    OnlineDisputeResolutionDocument, StockExchangeDisclosureDocument, OfferDocument,
    PreferentialIssueCertificate, QIBPlacementDocument, StatutoryFilingDocument,
    SECFilingsDocument, CreditRatingDocument, MemorandumAndArticles, MediaAgreementsDocument,
    PublicDepositsCircular, PressReleaseDocument, CorporateActionDocument, AnalystMeetDocument,
    NoticesOfMeetingDocument, ChangesInNameDocument, SubsistingAgreementDocument,
    StatementsDeviationDocument, UnclaimedDividendDocument,NewspaperPublication,
)

def investor_visibility(request):
    return {
        # Financials & Reports
        'show_quarterly': QuarterlyResultsDocument.objects.exists(),
        'show_annual': AnnualReports.objects.exists(),
        'show_highlights': FinancialHighlights.objects.exists(),
        'show_analyst': AnalystPresentations.objects.exists(),
        'show_monitoring': MonitoringAgencyReports.objects.exists(),

        # Corporate Governance
        'show_committee': CommitteeCompositionDocument.objects.exists(),
        'show_appointment': TermsAppointmentDocument.objects.exists(),
        'show_codeofconduct': CodeOfConductDocument.objects.exists(),
        'show_familiarization': FamiliarizationProgramDocument.objects.exists(),
        'show_vigil': VigilMechanismDocument.objects.exists(),
        'show_policies': PoliciesDocument.objects.exists(),
        'show_secretarial': SecretarialComplianceDocument.objects.exists(),
        'show_corp_gov_report': CorporateGovernanceReport.objects.exists(),

        # Shareholder Info
        'show_shareholding': ShareholdingPatternDocument.objects.exists(),
        'show_postal': PostalBallotDocument.objects.exists(),
        'show_unclaimed': UnclaimedDividendDocument.objects.exists(),
        'show_grievance': InvestorGrievanceDocument.objects.exists(),
        'show_rta': RTADetailsDocument.objects.exists(),
        'show_mandatory_rta': MandatoryRTADocument.objects.exists(),
        'show_employee_benefit': EmployeeBenefitSchemeDocument.objects.exists(),
        'show_odr': OnlineDisputeResolutionDocument.objects.exists(),

        # Regulatory Filings
        'show_stock_exchange': StockExchangeDisclosureDocument.objects.exists(),
        'show_offer': OfferDocument.objects.exists(),
        'show_preferential': PreferentialIssueCertificate.objects.exists(),
        'show_qib': QIBPlacementDocument.objects.exists(),
        'show_statutory': StatutoryFilingDocument.objects.exists(),
        'show_sec': SECFilingsDocument.objects.exists(),
        'show_credit_rating': CreditRatingDocument.objects.exists(),
        'show_newspaper_publications': NewspaperPublication.objects.exists(),


        # Other Disclosures
        'show_memorandum': MemorandumAndArticles.objects.exists(),
        'show_media_agreements': MediaAgreementsDocument.objects.exists(),
        'show_public_deposits': PublicDepositsCircular.objects.exists(),
        'show_press_release': PressReleaseDocument.objects.exists(),
        'show_corp_action': CorporateActionDocument.objects.exists(),
        'show_analyst_meet': AnalystMeetDocument.objects.exists(),
        'show_notices_meeting': NoticesOfMeetingDocument.objects.exists(),
        'show_changes_name': ChangesInNameDocument.objects.exists(),
        'show_subsisting_agreements': SubsistingAgreementDocument.objects.exists(),
        'show_statements_deviation': StatementsDeviationDocument.objects.exists(),
    }
