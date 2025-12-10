from django.contrib import admin
from .models import MemorandumAndArticles
from .models import MediaAgreementsDocument
from .models import PublicDepositsCircular
from .models import QuarterlyResultsDocument
from .models import PressReleaseDocument
from .models import CorporateActionDocument
from .models import AnalystMeetDocument, AnalystMeetSupportingFile  
from .models import NoticesOfMeetingDocument
from .models import ChangesInNameDocument
from .models import StockExchangeDisclosureDocument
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
from .models import BoardMember,OtherDirectorship
from .models import SubsistingAgreementDocument
from django.utils.html import format_html
from .models import KMPMember, KMPOwnership, SMPMember, SMPOwnership
from .models import AnnualReturns
from .models import FinancialReports
from .models import GalleryFolder, GalleryImage

@admin.register(MemorandumAndArticles)
class MemorandumAndArticlesAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at')

@admin.register(MediaAgreementsDocument)
class MediaAgreementsDocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at')

@admin.register(PublicDepositsCircular)
class PublicDepositsCircularAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at')

@admin.register(QuarterlyResultsDocument)
class QuarterlyResultsDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'quarter', 'year', 'report_date', 'uploaded_at')
    list_filter = ('section', 'quarter', 'year')
    search_fields = ('title',)

@admin.register(PressReleaseDocument)
class PressReleaseDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(CorporateActionDocument)
class CorporateActionDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

class AnalystMeetSupportingFileInline(admin.TabularInline):
    model = AnalystMeetSupportingFile
    extra = 1  # show at least one empty file input
    fields = ['file']

@admin.register(AnalystMeetDocument)
class AnalystMeetDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'event_name', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('event_name', 'title')
    inlines = [AnalystMeetSupportingFileInline]  # <-- THIS is what shows the multiple file inputs

@admin.register(NoticesOfMeetingDocument)
class NoticesOfMeetingDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)  # Allows admin filtering by section
    search_fields = ('title',)

@admin.register(ChangesInNameDocument)
class ChangesInNameDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(StockExchangeDisclosureDocument)
class StockExchangeDisclosureAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(CreditRatingDocument)
class CreditRatingDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(StatementsDeviationDocument)
class StatementsDeviationDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(OfferDocument)
class OfferDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(PreferentialIssueCertificate)
class PreferentialIssueCertificateAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(QIBPlacementDocument)
class QIBPlacementDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(StatutoryFilingDocument)
class StatutoryFilingDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(SECFilingsDocument)
class SECFilingsDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(ShareholdingPatternDocument)
class ShareholdingPatternDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)


@admin.register(PostalBallotDocument)
class PostalBallotDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)


@admin.register(UnclaimedDividendDocument)
class UnclaimedDividendDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(InvestorGrievanceDocument)
class InvestorGrievanceDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(RTADetailsDocument)
class RTADetailsDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)


@admin.register(MandatoryRTADocument)
class MandatoryRTADocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(EmployeeBenefitSchemeDocument)
class EmployeeBenefitSchemeDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(OnlineDisputeResolutionDocument)
class OnlineDisputeResolutionDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)


@admin.register(CommitteeCompositionDocument)
class CommitteeCompositionDocumentAdmin(admin.ModelAdmin):
    list_display = ("section", "name", "designation", "display_order")  # removed uploaded_at
    list_filter = ("section",)
    search_fields = ("name", "designation")
    ordering = ("section", "display_order", "name")
    fields = ("section", "name", "designation", "photo", "display_order")

@admin.register(TermsAppointmentDocument)
class TermsAppointmentDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(CodeOfConductDocument)
class CodeOfConductDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(FamiliarizationProgramDocument)
class FamiliarizationProgramDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(VigilMechanismDocument)
class VigilMechanismDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)


@admin.register(PoliciesDocument)
class PoliciesDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(SecretarialComplianceDocument)
class SecretarialComplianceDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(CorporateGovernanceReport)
class CorporateGovernanceReportAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(FinancialHighlights)
class FinancialHighlightsAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)


@admin.register(AnalystPresentations)
class AnalystPresentationsAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(MonitoringAgencyReports)
class MonitoringAgencyReportsAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(GeneralMeetingDocument)
class GeneralMeetingDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(AnnualReports)
class AnnualReportsAdmin(admin.ModelAdmin):
    list_display = ['title', 'section', 'financial_year', 'uploaded_at']
    list_filter = ['financial_year', 'section']
    search_fields = ['title', 'financial_year']

class OtherDirectorshipInline(admin.TabularInline):
    model = OtherDirectorship
    extra = 1

@admin.register(BoardMember)
class BoardMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation')
    inlines = [OtherDirectorshipInline]

@admin.register(SubsistingAgreementDocument)
class SubsistingAgreementDocumentAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

@admin.register(NewspaperPublication)
class NewspaperPublicationAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_at')
    list_filter = ('section',)
    search_fields = ('title',)

class KMPOwnershipInline(admin.TabularInline):
    model = KMPOwnership
    extra = 1
    fields = ("company_name", "role", "display_order")
    ordering = ("display_order",)

@admin.register(KMPMember)
class KMPMemberAdmin(admin.ModelAdmin):
    list_display = ("thumb", "name", "designation", "display_order")
    list_editable = ("display_order",)
    search_fields = ("name", "designation")
    ordering = ("display_order", "name")
    readonly_fields = ("thumb",)
    fields = ("thumb", "name", "designation", "brief_profile", "photo", "slug", "display_order")
    inlines = [KMPOwnershipInline]

    def thumb(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height:48px;width:48px;object-fit:cover;border-radius:9999px;" />', obj.photo.url)
        return "—"
    thumb.short_description = "Photo"


class SMPOwnershipInline(admin.TabularInline):
    model = SMPOwnership
    extra = 1
    fields = ("company_name", "role", "display_order")
    ordering = ("display_order",)

@admin.register(SMPMember)
class SMPMemberAdmin(admin.ModelAdmin):
    list_display = ("thumb", "name", "designation", "display_order")
    list_editable = ("display_order",)
    search_fields = ("name", "designation")
    ordering = ("display_order", "name")
    readonly_fields = ("thumb",)
    fields = ("thumb", "name", "designation", "brief_profile", "photo", "slug", "display_order")
    inlines = [SMPOwnershipInline]

    def thumb(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height:48px;width:48px;object-fit:cover;border-radius:9999px;" />', obj.photo.url)
        return "—"
    thumb.short_description = "Photo"

@admin.register(AnnualReturns)
class AnnualReturnsAdmin(admin.ModelAdmin):   # ✅ separate admin
    list_display = ("financial_year", "title", "uploaded_at")
    list_filter = ("financial_year",)
    search_fields = ("title", "financial_year")

@admin.register(FinancialReports)
class FinancialReportsAdmin(admin.ModelAdmin):
    list_display = ['title', 'section', 'financial_year', 'uploaded_at']
    list_filter = ['financial_year', 'section']
    search_fields = ['title', 'financial_year']


class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 1


@admin.register(GalleryFolder)
class GalleryFolderAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "created_at")
    search_fields = ("name",)
    inlines = [GalleryImageInline]


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("title", "folder", "uploaded_at", "is_active")
    list_filter = ("folder", "is_active")
    search_fields = ("title", "folder__name")


#-----new file: investors_page/settings.py--------------------


from django.contrib import admin
from .models import (
    HeroSection,
    AboutLearnfluence, CourseItem,
    AboutLakshya, LeadershipMember
)

# ---------- Singletons: allow only one row ----------
class SingleInstanceAdmin(admin.ModelAdmin):
    """Prevents adding more than one instance."""
    def has_add_permission(self, request):
        has_perm = super().has_add_permission(request)
        if has_perm and self.model.objects.exists():
            return False
        return has_perm

# ---------- Hero ----------
@admin.register(HeroSection)
class HeroSectionAdmin(SingleInstanceAdmin):
    list_display = ("__str__", "is_active")
    fieldsets = (
        ("Visibility", {"fields": ("is_active",)}),
        ("Background", {"fields": ("background_image",)}),
        ("Texts", {"fields": ("badge_text", "headline", "subheadline")}),
        ("CTA", {"fields": ("cta_text", "cta_href")}),
    )

# ---------- About Learnfluence ----------
class CourseItemInline(admin.TabularInline):
    model = CourseItem
    extra = 1
    fields = ("title", "is_active", "sort_order")
    ordering = ("sort_order",)

@admin.register(AboutLearnfluence)
class AboutLearnfluenceAdmin(SingleInstanceAdmin):
    list_display = ("__str__", "is_active")
    fieldsets = (
        ("Visibility", {"fields": ("is_active",)}),
        ("Headings", {"fields": ("title", "subtitle")}),
        ("Paragraphs", {"fields": ("paragraph_1", "paragraph_2", "paragraph_3")}),
    )
    inlines = [CourseItemInline]

# ---------- About Lakshya ----------
# investor/admin.py
from django.contrib import admin
from django.utils.html import format_html
from .models import AboutLakshya, LeadershipMember


class LeadershipInline(admin.TabularInline):
    model = LeadershipMember
    extra = 1
    fields = ("name", "role", "photo", "is_active", "sort_order", "photo_preview")
    readonly_fields = ("photo_preview",)
    ordering = ("sort_order",)

    def photo_preview(self, obj):
        if obj and obj.photo:
            return format_html('<img src="{}" style="height:70px;border-radius:6px;" />', obj.photo.url)
        return "—"
    photo_preview.short_description = "Preview"


@admin.register(LeadershipMember)
class LeadershipMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "about_lakshya", "is_active", "sort_order")
    list_filter = ("about_lakshya", "is_active")
    search_fields = ("name", "role")
    ordering = ("about_lakshya", "sort_order")


@admin.register(AboutLakshya)
class AboutLakshyaAdmin(admin.ModelAdmin):
    list_display = (
        "is_active", "title", "subtitle_short", "leader_name",
        "leader_designation", "show_leadership_grid",
        "preview_ambassador", "preview_leader",
    )
    list_filter = ("is_active", "show_leadership_grid")
    search_fields = (
        "title", "subtitle", "body",
        "leader_name", "leader_designation", "leader_message", "business_overview"
    )
    readonly_fields = ("preview_ambassador", "preview_leader")

    fieldsets = (
        ("Basics", {
            "fields": ("is_active", "title", "subtitle", "body")
        }),
        ("CTA", {
            "fields": ("button_text", "button_href")
        }),
        ("Ambassador Image", {
            "fields": ("ambassador_image", "ambassador_alt", "preview_ambassador")
        }),
        ("Leadership (single on About)", {
            "fields": (
                "leader_name", "leader_designation", "leader_message",
                "leader_photo", "leader_photo_alt", "preview_leader"
            )
        }),
        ("Business Overview", {
            "fields": ("business_overview",)
        }),
        ("Sections Visibility", {
            "fields": ("show_leadership_grid",)   # <-- toggle whole grid
        }),
    )

    inlines = [LeadershipInline]  # inline per-card control

    # Helpers
    def subtitle_short(self, obj):
        return (obj.subtitle[:60] + "…") if obj.subtitle and len(obj.subtitle) > 60 else obj.subtitle
    subtitle_short.short_description = "Subtitle"

    def preview_ambassador(self, obj):
        if obj.ambassador_image:
            return format_html('<img src="{}" style="max-height:100px;border-radius:6px;" />', obj.ambassador_image.url)
        return "—"
    preview_ambassador.short_description = "Ambassador Preview"

    def preview_leader(self, obj):
        if obj.leader_photo:
            return format_html('<img src="{}" style="max-height:100px;border-radius:6px;" />', obj.leader_photo.url)
        return "—"
    preview_leader.short_description = "Leader Preview"


#---------Stries--------

from django.contrib import admin
from .models import StorySection

@admin.register(StorySection)
class StorySectionAdmin(admin.ModelAdmin):
    list_display = ("display_order", "heading", "subheading", "content_place", "image_place")
    ordering = ("display_order",)
    list_editable = ("heading", "subheading", "content_place", "image_place")
    search_fields = ("heading", "subheading", "content")



from django.contrib import admin
from django.http import HttpResponse
from openpyxl import Workbook
from .models import ContactSubmission

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "submitted_at")
    search_fields = ("name", "email", "subject", "message")
    list_filter = ("submitted_at",)
    actions = ["export_as_xlsx"]

    def export_as_xlsx(self, request, queryset):
        wb = Workbook()
        ws = wb.active
        ws.title = "Contact Submissions"

        # header
        ws.append(["Name", "Email", "Subject", "Message", "Submitted At"])

        # rows
        for obj in queryset:
            ws.append([
                obj.name, obj.email, obj.subject, obj.message,
                obj.submitted_at.strftime("%Y-%m-%d %H:%M")
            ])

        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = "attachment; filename=contact_submissions.xlsx"
        wb.save(response)
        return response

    export_as_xlsx.short_description = "Export selected to XLSX"


# investor/admin.py
from django.contrib import admin
from django.utils.html import format_html
from .models import StoryVideo

@admin.register(StoryVideo)
class StoryVideoAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "order", "published_at", "thumb_preview")
    list_editable = ("is_active", "order")
    search_fields = ("title", "youtube_url")
    list_filter = ("is_active",)

    def thumb_preview(self, obj):
        url = obj.chosen_thumb
        return format_html('<img src="{}" style="height:48px;border-radius:6px;" />', url)
    thumb_preview.short_description = "Thumbnail"


from django.contrib import admin
from django.utils.html import format_html
from .models import NewsArticle

@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "is_featured", "created_at", "updated_at", "preview")
    list_filter = ("is_active", "is_featured", "created_at")
    search_fields = ("title", "subtitle", "description")
    readonly_fields = ("created_at", "updated_at", "preview")

    fieldsets = (
        (None, {
            "fields": ("title", "subtitle", "description", "image", "preview")
        }),
        ("Link", {
            "fields": ("link_url", "link_text")
        }),
        ("Visibility", {
            "fields": ("is_active", "is_featured")
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at")
        }),
    )

    @admin.display(description="Preview")
    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:80px;border-radius:6px;">', obj.image.url)
        return "-"

from django.contrib import admin
from .models import GroupCompany, GroupFinancialReport


@admin.register(GroupCompany)
class GroupCompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(GroupFinancialReport)
class GroupFinancialReportAdmin(admin.ModelAdmin):
    list_display = ("title", "financial_year", "section", "group_company", "uploaded_at")
    list_filter = ("section", "financial_year", "group_company")
    search_fields = ("title", "financial_year", "group_company__name")
    autocomplete_fields = ("group_company",)
    date_hierarchy = "uploaded_at"


from django.contrib import admin
from .models import MaterialCreditorDocument

@admin.register(MaterialCreditorDocument)
class MaterialCreditorDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "uploaded_at", "is_active")
    list_filter = ("is_active", "uploaded_at")
    search_fields = ("title",)


from .models import IndustryReportDocument
@admin.register(IndustryReportDocument)
class IndustryReportDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "section", "uploaded_at")
    list_filter = ("section", "uploaded_at")
    search_fields = ("title",)

from django.contrib import admin
from .models import CompanyOfferDocument

@admin.register(CompanyOfferDocument)
class CompanyOfferDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "uploaded_at")
    search_fields = ("title",)
    date_hierarchy = "uploaded_at"

from .models import IPOAudioVisualVideo

@admin.register(IPOAudioVisualVideo)
class IPOAudioVisualVideoAdmin(admin.ModelAdmin):
    list_display = ("title", "section", "language", "is_active", "sort_order", "uploaded_at")
    list_filter = ("section", "language", "is_active")
    search_fields = ("title",)
    ordering = ("section", "language", "sort_order", "-uploaded_at")
    fieldsets = (
        ("Classification", {"fields": ("section", "language", "is_active", "sort_order")}),
        ("Media", {"fields": ("title", "video", "poster", "captions_vtt")}),
    )
