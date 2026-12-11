"""Pure backend-owned wire contracts. Text is inert data, never markup or authority."""
from typing import Annotated, Literal
from unicodedata import normalize

from pydantic import BaseModel, ConfigDict, Field, RootModel, StringConstraints, field_validator, model_validator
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
                              validate_by_alias=True, validate_by_name=False, serialize_by_alias=True,
                              json_schema_serialization_defaults_required=True)

    @field_validator("*", mode="after")
    @classmethod
    def nonblank(cls, value, info):
        if cls.__name__ in {"SnapshotPage", "SourceSegment"} and info.field_name == "text":
            return value
        if cls.__name__ in {"QuizReference", "FlashcardReference"} and info.field_name == "excerpt":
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
    original_language: Literal["nb", "en", "und"]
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
    code: Literal["saved-material", "location-not-factual-review", "limited-source-scope", "normalized-match", "excluded-text", "graphical-material"]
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


# A handle is an explicit caller-held capability, never a cookie or URL parameter.
OpaqueHandle = Annotated[str, StringConstraints(min_length=43, max_length=43, pattern=r"^[A-Za-z0-9_-]{43}$")]
DemoDocument = Literal["strategisk-ledelse-v2"]


class CreateSessionRequest(Contract):
    document_id: DemoDocument
    language: Language
    detail: Detail
    acknowledged: Literal[True]

    @field_validator("acknowledged", mode="before")
    @classmethod
    def explicit_acknowledgement(cls, value):
        if value is not True:
            raise ValueError("Explicit acknowledgement required")
        return value


class GenerationIntent(Contract):
    """Current server-issued intent binds one function to its retained source."""
    source_attempt_id: OpaqueHandle
    intent_id: OpaqueHandle


class EmptySessionRequest(Contract):
    """Text-free control intent; no settings, timestamps or completion payload."""


class Lease(Contract):
    """Server-monotonic remaining duration at response construction, in milliseconds."""
    remaining_ms: Annotated[int, Field(ge=0, le=1800000)]
    heartbeat_interval_ms: Literal[60000] = 60000


GenerationCode = Literal["setup-required", "context-limit", "cost-limit", "accounting", "service-failed", "timeout", "invalid-result", "stale", "cancelled"]


class AttemptState(Contract):
    id: OpaqueHandle
    status: Literal["loading", "accepted", "rejected"]
    code: GenerationCode | None = None


class SessionView(Contract):
    document_id: Identifier
    generation_intents: dict[Literal["summary", "quiz", "flashcards"], OpaqueHandle] = {}
    document_instance_id: OpaqueHandle
    language: Language
    detail: Detail
    acknowledged: Literal[True]
    lease: Lease
    attempt: AttemptState | None
    summary: AcceptedSummary | None
    quiz_attempt: "QuizAttemptState | None"
    quiz: "AcceptedQuiz | None"
    flashcard_attempt: "FlashcardAttemptState | None"
    flashcards: "AcceptedFlashcards | None"


class SessionFailure(Contract):
    status: Literal["rejected"] = "rejected"
    code: Literal["invalid-request", "unavailable", "capacity", "saved-unavailable", "busy", "setup-required"]


class SessionCreated(Contract):
    status: Literal["created"] = "created"
    session_handle: OpaqueHandle
    session: SessionView


class SessionActive(Contract):
    status: Literal["active"] = "active"
    session: SessionView


class SessionRenewed(Contract):
    status: Literal["renewed"] = "renewed"
    lease: Lease


class SessionEnded(Contract):
    status: Literal["ended"] = "ended"


class SummaryStarted(Contract):
    status: Literal["loading"] = "loading"
    attempt_id: OpaqueHandle
    lease: Lease


class CreateSessionOutcome(RootModel[Annotated[SessionCreated | SessionFailure, Field(discriminator="status")]]):
    pass


class ReadSessionOutcome(RootModel[Annotated[SessionActive | SessionFailure, Field(discriminator="status")]]):
    pass


class HeartbeatOutcome(RootModel[Annotated[SessionRenewed | SessionFailure, Field(discriminator="status")]]):
    pass


class EndSessionOutcome(RootModel[Annotated[SessionEnded | SessionFailure, Field(discriminator="status")]]):
    pass


class SummaryAttemptOutcome(RootModel[Annotated[SummaryStarted | SessionFailure, Field(discriminator="status")]]):
    pass


# Quiz v1 freezes ordered questions/options and zero-based answer indexing.
# Candidates cannot assign identities, filenames, choices, counts, scores or actions.
MAX_QUIZ_QUESTIONS = 10
MAX_QUIZ_SOURCES = 80
QuizPrompt = Annotated[str, StringConstraints(min_length=1, max_length=1200)]
QuizOption = Annotated[str, StringConstraints(min_length=1, max_length=600, pattern=r"\S")]
QuizExplanation = Annotated[str, StringConstraints(min_length=1, max_length=2400)]
QuizOptions = Annotated[list[QuizOption], Field(min_length=4, max_length=4)]
QuizIndex = Annotated[int, Field(ge=0, le=3)]


class QuizReference(CandidateReference):
    # Empty text is a source failure for Quiz; wrong type/oversize is a shape failure.
    excerpt: Annotated[str, StringConstraints(max_length=4000)]


class QuizQuestionCandidate(Contract):
    question: QuizPrompt
    options: QuizOptions
    correct_option_index: QuizIndex
    explanation: QuizExplanation
    references: Annotated[list[QuizReference], Field(min_length=1, max_length=8)]

    @field_validator("options")
    @classmethod
    def distinct_options(cls, value):
        keys = {" ".join(normalize("NFC", option).split()) for option in value}
        if any(not option.strip() for option in value) or len(keys) != 4:
            raise ValueError("four distinct nonblank options required")
        return value


class QuizCandidate(Contract):
    version: Literal[1]
    language: Language
    questions: Annotated[list[QuizQuestionCandidate], Field(min_length=1, max_length=MAX_QUIZ_QUESTIONS)]

    @field_validator("version", mode="before")
    @classmethod
    def integer_version(cls, value):
        if type(value) is not int:
            raise ValueError("integer version required")
        return value

    @model_validator(mode="after")
    def bounded_text(self):
        if sum(len(q.question) + sum(map(len, q.options)) + len(q.explanation) for q in self.questions) > 24000:
            raise ValueError("quiz text too long")
        return self


class QuizVariantRecord(Contract):
    language: Language
    sha256: Digest


class QuizManifest(Contract):
    version: Literal[1]
    document_id: Identifier
    pdf_sha256: Digest
    pages_sha256: Digest
    variants: Annotated[list[QuizVariantRecord], Field(min_length=2, max_length=2)]

    @field_validator("version", mode="before")
    @classmethod
    def integer_version(cls, value):
        if type(value) is not int:
            raise ValueError("integer version required")
        return value

    @model_validator(mode="after")
    def exact_languages(self):
        if {v.language for v in self.variants} != {"nb", "en"}:
            raise ValueError("exactly two distinct languages required")
        return self


class AcceptedQuizQuestion(Contract):
    id: Identifier
    question: QuizPrompt
    options: QuizOptions
    correct_option_index: QuizIndex
    explanation: QuizExplanation
    source_ids: Annotated[list[Identifier], Field(min_length=1, max_length=8)]

    @field_validator("options")
    @classmethod
    def distinct_options(cls, value):
        return QuizQuestionCandidate.distinct_options(value)


class QuizNotice(Contract):
    code: Literal["saved-material", "location-not-factual-review", "limited-source-scope", "normalized-match", "excluded-text", "graphical-material", "reduced-set"]
    text: ShortText


class AcceptedQuiz(Contract):
    version: Literal[1]
    id: Identifier
    document_id: Identifier
    language: Language
    actual_count: Annotated[int, Field(ge=1, le=MAX_QUIZ_QUESTIONS)]
    questions: Annotated[list[AcceptedQuizQuestion], Field(min_length=1, max_length=MAX_QUIZ_QUESTIONS)]
    sources: Annotated[list[AcceptedSource], Field(min_length=1, max_length=MAX_QUIZ_SOURCES)]
    notices: Annotated[list[QuizNotice], Field(min_length=1, max_length=8)]

    @field_validator("version", mode="before")
    @classmethod
    def integer_version(cls, value):
        return QuizCandidate.integer_version(value)

    @model_validator(mode="after")
    def coherent_result(self):
        source_ids = [s.id for s in self.sources]
        referenced = {s for q in self.questions for s in q.source_ids}
        if (self.actual_count != len(self.questions)
                or len({q.id for q in self.questions}) != self.actual_count
                or len(set(source_ids)) != len(source_ids) or referenced != set(source_ids)
                or sum(len(s.text) for source in self.sources for s in source.segments) > MAX_SOURCE_CONTEXT_CHARACTERS):
            raise ValueError("inconsistent accepted quiz")
        return self


class QuizAccepted(Contract):
    status: Literal["accepted"] = "accepted"
    quiz: AcceptedQuiz


class QuizUnavailable(Contract):
    status: Literal["unavailable"] = "unavailable"
    code: Literal["saved-unavailable"] = "saved-unavailable"


class QuizInvalid(Contract):
    status: Literal["invalid"] = "invalid"
    code: Literal["saved-invalid"] = "saved-invalid"


class QuizLoadOutcome(RootModel[Annotated[QuizAccepted | QuizUnavailable | QuizInvalid, Field(discriminator="status")]]):
    pass


class QuizAttemptState(Contract):
    id: OpaqueHandle
    status: Literal["loading", "accepted", "rejected"]
    code: Literal["saved-unavailable", "saved-invalid", "operation-failed"] | GenerationCode | None = None


class QuizStarted(Contract):
    status: Literal["loading"] = "loading"
    attempt_id: OpaqueHandle
    lease: Lease


class QuizAttemptOutcome(RootModel[Annotated[QuizStarted | SessionFailure, Field(discriminator="status")]]):
    pass





# Flashcards v1: answer-side source associations, with no practice state or keys.
MAX_FLASHCARDS = 10
MAX_FLASHCARD_SOURCES = 80
FlashcardFront = Annotated[str, StringConstraints(min_length=1, max_length=1200, pattern=r"\S")]
FlashcardAnswer = Annotated[str, StringConstraints(min_length=1, max_length=2400, pattern=r"\S")]


class FlashcardReference(CandidateReference):
    # Empty excerpts fail source resolution, rather than whole-reply shape validation.
    excerpt: Annotated[str, StringConstraints(max_length=4000)]


class FlashcardCandidateItem(Contract):
    front: FlashcardFront
    answer: FlashcardAnswer
    references: Annotated[list[FlashcardReference], Field(min_length=1, max_length=8)]


class FlashcardCandidate(Contract):
    version: Literal[1]
    language: Language
    cards: Annotated[list[FlashcardCandidateItem], Field(min_length=1, max_length=MAX_FLASHCARDS)]

    @field_validator("version", mode="before")
    @classmethod
    def integer_version(cls, value):
        return QuizCandidate.integer_version(value)

    @model_validator(mode="after")
    def bounded_text(self):
        if sum(len(c.front) + len(c.answer) for c in self.cards) > 24000:
            raise ValueError("flashcard text too long")
        return self


class FlashcardVariantRecord(Contract):
    language: Language
    sha256: Digest


class FlashcardManifest(Contract):
    version: Literal[1]
    document_id: Identifier
    pdf_sha256: Digest
    pages_sha256: Digest
    variants: Annotated[list[FlashcardVariantRecord], Field(min_length=2, max_length=2)]

    @field_validator("version", mode="before")
    @classmethod
    def integer_version(cls, value):
        return QuizCandidate.integer_version(value)

    @model_validator(mode="after")
    def exact_languages(self):
        if {v.language for v in self.variants} != {"nb", "en"}:
            raise ValueError("exactly two distinct languages required")
        return self


class AcceptedFlashcardAnswer(Contract):
    text: FlashcardAnswer
    source_ids: Annotated[list[Identifier], Field(min_length=1, max_length=8)]


class AcceptedFlashcard(Contract):
    id: Identifier
    front: FlashcardFront
    answer: AcceptedFlashcardAnswer


class FlashcardNotice(Contract):
    code: Literal["saved-material", "location-not-factual-review", "limited-source-scope", "normalized-match", "excluded-text", "graphical-material", "reduced-set"]
    text: ShortText


class AcceptedFlashcards(Contract):
    version: Literal[1]
    id: Identifier
    document_id: Identifier
    language: Language
    actual_count: Annotated[int, Field(ge=1, le=MAX_FLASHCARDS)]
    cards: Annotated[list[AcceptedFlashcard], Field(min_length=1, max_length=MAX_FLASHCARDS)]
    sources: Annotated[list[AcceptedSource], Field(min_length=1, max_length=MAX_FLASHCARD_SOURCES)]
    notices: Annotated[list[FlashcardNotice], Field(min_length=1, max_length=8)]

    @field_validator("version", mode="before")
    @classmethod
    def integer_version(cls, value):
        return QuizCandidate.integer_version(value)

    @model_validator(mode="after")
    def coherent_result(self):
        source_ids = [s.id for s in self.sources]
        referenced = {s for c in self.cards for s in c.answer.source_ids}
        if (self.actual_count != len(self.cards)
                or len({c.id for c in self.cards}) != self.actual_count
                or len(set(source_ids)) != len(source_ids) or referenced != set(source_ids)
                or sum(len(s.text) for source in self.sources for s in source.segments) > MAX_SOURCE_CONTEXT_CHARACTERS):
            raise ValueError("inconsistent accepted flashcards")
        return self


class FlashcardAccepted(Contract):
    status: Literal["accepted"] = "accepted"
    flashcards: AcceptedFlashcards


class FlashcardUnavailable(Contract):
    status: Literal["unavailable"] = "unavailable"
    code: Literal["saved-unavailable"] = "saved-unavailable"


class FlashcardInvalid(Contract):
    status: Literal["invalid"] = "invalid"
    code: Literal["saved-invalid"] = "saved-invalid"


class FlashcardLoadOutcome(RootModel[Annotated[FlashcardAccepted | FlashcardUnavailable | FlashcardInvalid, Field(discriminator="status")]]):
    pass


class FlashcardAttemptState(QuizAttemptState):
    pass


class FlashcardStarted(QuizStarted):
    pass


class FlashcardAttemptOutcome(RootModel[Annotated[FlashcardStarted | SessionFailure, Field(discriminator="status")]]):
    pass


SessionView.model_rebuild()

# Internal own-PDF protocol. Time units are milliseconds; sizes count actual bytes.
# These contracts deliberately contain no extraction text or SourceReady authority.
class PreparationRegistration(Contract):
    source_sha256: Digest
    language: Language
    detail: Detail
    acknowledged: Literal[True]

    @field_validator("acknowledged", mode="before")
    @classmethod
    def explicit_acknowledgement(cls, value):
        if value is not True:
            raise ValueError("explicit acknowledgement required")
        return value


PreparationCode = Literal["invalid-request", "unavailable", "busy", "capacity", "input-limit", "unsupported", "protected", "damaged", "decode", "page-limit", "text-limit", "ipc", "timeout", "memory", "monitor", "worker", "cancelled", "cleanup", "source-mismatch", "incomplete", "insufficient-text", "unreliable-text", "retained-limit"]


class PreparationFailure(Contract):
    status: Literal["failed"] = "failed"
    code: PreparationCode


class PreparationRegistered(Contract):
    status: Literal["registered"] = "registered"
    session_handle: OpaqueHandle
    attempt_id: OpaqueHandle
    document_instance_id: OpaqueHandle
    upload_limit_bytes: Literal[10485760] = 10485760
    upload_remaining_ms: Annotated[int, Field(ge=0, le=30000)]
    lease: Lease


class PreparationNotice(Contract):
    code: Literal["excluded-text", "graphical-material"]
    pages: Annotated[list[Annotated[int, Field(ge=1, le=50)]], Field(min_length=1, max_length=50)]
    text: ShortText


class PreparationStatus(Contract):
    status: Literal["preparation"] = "preparation"
    attempt_id: OpaqueHandle
    phase: Literal["registered", "checking", "extracting", "assessing", "complete", "source-ready", "failed", "cancelled"]
    received_bytes: Annotated[int, Field(ge=0, le=10485760)] = 0
    page_count: Annotated[int | None, Field(ge=1, le=50)] = None
    code: PreparationCode | None = None
    lease: Lease
    notices: Annotated[list[PreparationNotice], Field(max_length=100)] = []
    recovery: ShortText | None = None

    @model_validator(mode="after")
    def coherent_phase(self):
        terminal_failure = self.phase in ("failed", "cancelled")
        if self.notices and self.phase != "source-ready":
            raise ValueError("notices require accepted scope")
        if (terminal_failure != (self.code is not None)
                or (self.phase in ("complete", "source-ready")) != (self.page_count is not None)
                or (self.phase == "cancelled" and self.code != "cancelled")
                or (self.phase == "failed" and self.code == "cancelled")):
            raise ValueError("inconsistent preparation phase")
        return self


class PreparationRegistrationOutcome(RootModel[Annotated[PreparationRegistered | PreparationFailure, Field(discriminator="status")]]):
    pass


class PreparationControlOutcome(RootModel[Annotated[PreparationStatus | PreparationFailure, Field(discriminator="status")]]):
    pass


class StartupCapability(Contract):
    """Advisory UI selection only; grants no admission or transfer authority."""
    startup: Literal["saved", "own-pdf"]
