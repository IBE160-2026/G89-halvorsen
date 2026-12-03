"""Pure backend-owned wire contracts. Text is inert data, never markup or authority."""
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator, model_validator
from pydantic.alias_generators import to_camel

Text = Annotated[str, StringConstraints(min_length=1, max_length=12000)]
ShortText = Annotated[str, StringConstraints(min_length=1, max_length=240)]
Identifier = Annotated[str, StringConstraints(pattern=r"^[a-z][a-z0-9-]{0,79}$")]
Digest = Annotated[str, StringConstraints(pattern=r"^[a-f0-9]{64}$")]
Language = Literal["nb", "en"]
Detail = Literal["brief", "detailed"]
MAX_SUMMARY_SOURCES = 3200
MAX_SOURCE_CONTEXT_CHARACTERS = 240000


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True, alias_generator=to_camel,
                              validate_by_alias=True, validate_by_name=False, serialize_by_alias=True)

    @field_validator("*", mode="after")
    @classmethod
    def nonblank(cls, value, info):
        if cls.__name__ in {"SnapshotPage", "SourceSegment"} and info.field_name == "text":
            return value
        if isinstance(value, str) and not value.strip():
            raise ValueError("blank text")
        return value


class HealthResponse(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    status: Literal["ok"]


class TextRun(Contract):
    text: Text
    emphasis: Literal["plain", "strong", "emphasis"]


Runs = Annotated[list[TextRun], Field(min_length=1, max_length=24)]


class CandidateReference(Contract):
    physical_page: Annotated[int, Field(ge=1, le=500)]
    excerpt: Annotated[str, StringConstraints(min_length=1, max_length=4000)]


References = Annotated[list[CandidateReference], Field(min_length=1, max_length=8)]


class HeadingBlock(Contract):
    type: Literal["heading"]
    level: Literal[2, 3]
    content: Runs

    @field_validator("level", mode="before")
    @classmethod
    def integer_level(cls, value):
        if type(value) is not int:
            raise ValueError("integer heading level required")
        return value


class CandidateProse(Contract):
    type: Literal["prose"]
    content: Runs
    references: References


class CandidateListItem(Contract):
    content: Runs
    references: References


class CandidateList(Contract):
    type: Literal["list"]
    items: Annotated[list[CandidateListItem], Field(min_length=1, max_length=20)]


CandidateBlock = Annotated[HeadingBlock | CandidateProse | CandidateList, Field(discriminator="type")]


class SummaryCandidate(Contract):
    language: Language
    detail: Detail
    blocks: Annotated[list[CandidateBlock], Field(min_length=1, max_length=60)]

    @model_validator(mode="after")
    def readable_shape(self):
        if not isinstance(self.blocks[0], HeadingBlock) or not any(
            isinstance(b, (CandidateProse, CandidateList)) for b in self.blocks
        ):
            raise ValueError("heading and study content required")
        if sum(len(r.text) for b in self.blocks for r in (
            [r for item in b.items for r in item.content] if isinstance(b, CandidateList) else b.content
        )) > 24000:
            raise ValueError("summary too long")
        if sum(len(item.references) for b in self.blocks for item in (
            b.items if isinstance(b, CandidateList) else [b] if isinstance(b, CandidateProse) else []
        )) > MAX_SUMMARY_SOURCES:
            raise ValueError("too many contributing references")
        return self


class SnapshotPage(Contract):
    physical_page: Annotated[int, Field(ge=1, le=500)]
    text: Annotated[str, StringConstraints(max_length=30000)]
    source_eligible: bool
    excluded_excerpts: Annotated[list[Text], Field(max_length=100)]


class PageSnapshot(Contract):
    document_id: Identifier
    pdf_sha256: Digest
    original_language: Language
    pages: Annotated[list[SnapshotPage], Field(min_length=1, max_length=500)]

    @model_validator(mode="after")
    def physical_slots(self):
        if [p.physical_page for p in self.pages] != list(range(1, len(self.pages) + 1)):
            raise ValueError("physical page slots must be contiguous from one")
        for p in self.pages:
            if p.source_eligible and not p.text.strip():
                raise ValueError("eligible page needs text")
            if any(not x.strip() or x not in p.text for x in p.excluded_excerpts):
                raise ValueError("excluded fragment must occur in original text")
        return self


class VariantRecord(Contract):
    language: Language
    detail: Detail
    sha256: Digest


class DemoManifest(Contract):
    document_id: Identifier
    file_name: ShortText
    pdf_sha256: Digest
    pages_sha256: Digest
    page_count: Annotated[int, Field(ge=1, le=500)]
    variants: Annotated[list[VariantRecord], Field(min_length=4, max_length=4)]

    @model_validator(mode="after")
    def exact_variants(self):
        if {(v.language, v.detail) for v in self.variants} != {
            (lang, detail) for lang in ("nb", "en") for detail in ("brief", "detailed")
        }:
            raise ValueError("exactly four distinct variant settings required")
        return self


class SourceSegment(Contract):
    text: Annotated[str, StringConstraints(min_length=1, max_length=30000)]
    highlighted: bool


class AcceptedSource(Contract):
    id: Identifier
    file_name: ShortText
    physical_page: Annotated[int, Field(ge=1, le=500)]
    original_language: Language
    match: Literal["exact", "normalized"]
    segments: Annotated[list[SourceSegment], Field(min_length=1, max_length=3)]


class AcceptedProse(Contract):
    type: Literal["prose"]
    content: Runs
    source_ids: Annotated[list[Identifier], Field(min_length=1, max_length=8)]


class AcceptedListItem(Contract):
    content: Runs
    source_ids: Annotated[list[Identifier], Field(min_length=1, max_length=8)]


class AcceptedList(Contract):
    type: Literal["list"]
    items: Annotated[list[AcceptedListItem], Field(min_length=1, max_length=20)]


AcceptedBlock = Annotated[HeadingBlock | AcceptedProse | AcceptedList, Field(discriminator="type")]


class SummaryNotice(Contract):
    code: Literal["saved-material", "location-not-factual-review", "limited-source-scope", "normalized-match"]
    text: ShortText


class AcceptedSummary(Contract):
    id: Identifier
    document_id: Identifier
    language: Language
    detail: Detail
    blocks: Annotated[list[AcceptedBlock], Field(min_length=1, max_length=60)]
    sources: Annotated[list[AcceptedSource], Field(min_length=1, max_length=MAX_SUMMARY_SOURCES)]
    notices: Annotated[list[SummaryNotice], Field(min_length=1, max_length=8)]

    @model_validator(mode="after")
    def bounded_context(self):
        if sum(len(segment.text) for source in self.sources for segment in source.segments) > MAX_SOURCE_CONTEXT_CHARACTERS:
            raise ValueError("source context too long")
        return self
