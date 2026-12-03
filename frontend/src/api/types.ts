// Generated from backend/app/contracts.py via schema.json. Do not edit.

/**
 * @minItems 1
 * @maxItems 60
 */
export type Blocks = [HeadingBlock | AcceptedProse | AcceptedList, ...(HeadingBlock | AcceptedProse | AcceptedList)[]]
/**
 * @minItems 1
 * @maxItems 24
 */
export type Content = [TextRun, ...TextRun[]]
export type Emphasis = 'plain' | 'strong' | 'emphasis'
export type Text = string
export type Level = 2 | 3
export type Type = 'heading'
/**
 * @minItems 1
 * @maxItems 24
 */
export type Content1 = [TextRun, ...TextRun[]]
/**
 * @minItems 1
 * @maxItems 8
 */
export type Sourceids =
  | [string]
  | [string, string]
  | [string, string, string]
  | [string, string, string, string]
  | [string, string, string, string, string]
  | [string, string, string, string, string, string]
  | [string, string, string, string, string, string, string]
  | [string, string, string, string, string, string, string, string]
export type Type1 = 'prose'
/**
 * @minItems 1
 * @maxItems 20
 */
export type Items =
  | [AcceptedListItem]
  | [AcceptedListItem, AcceptedListItem]
  | [AcceptedListItem, AcceptedListItem, AcceptedListItem]
  | [AcceptedListItem, AcceptedListItem, AcceptedListItem, AcceptedListItem]
  | [AcceptedListItem, AcceptedListItem, AcceptedListItem, AcceptedListItem, AcceptedListItem]
  | [AcceptedListItem, AcceptedListItem, AcceptedListItem, AcceptedListItem, AcceptedListItem, AcceptedListItem]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
  | [
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem,
      AcceptedListItem
    ]
/**
 * @minItems 1
 * @maxItems 24
 */
export type Content2 = [TextRun, ...TextRun[]]
/**
 * @minItems 1
 * @maxItems 8
 */
export type Sourceids1 =
  | [string]
  | [string, string]
  | [string, string, string]
  | [string, string, string, string]
  | [string, string, string, string, string]
  | [string, string, string, string, string, string]
  | [string, string, string, string, string, string, string]
  | [string, string, string, string, string, string, string, string]
export type Type2 = 'list'
export type Detail = 'brief' | 'detailed'
export type Documentid = string
export type Id = string
export type Language = 'nb' | 'en'
/**
 * @minItems 1
 * @maxItems 8
 */
export type Notices =
  | [SummaryNotice]
  | [SummaryNotice, SummaryNotice]
  | [SummaryNotice, SummaryNotice, SummaryNotice]
  | [SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice]
  | [SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice]
  | [SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice]
  | [SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice, SummaryNotice]
  | [
      SummaryNotice,
      SummaryNotice,
      SummaryNotice,
      SummaryNotice,
      SummaryNotice,
      SummaryNotice,
      SummaryNotice,
      SummaryNotice
    ]
export type Code = 'saved-material' | 'location-not-factual-review' | 'limited-source-scope' | 'normalized-match'
export type Text1 = string
/**
 * @minItems 1
 * @maxItems 3200
 */
export type Sources = [AcceptedSource, ...AcceptedSource[]]
export type Filename = string
export type Id1 = string
export type Match = 'exact' | 'normalized'
export type Originallanguage = 'nb' | 'en'
export type Physicalpage = number
/**
 * @minItems 1
 * @maxItems 3
 */
export type Segments = [SourceSegment] | [SourceSegment, SourceSegment] | [SourceSegment, SourceSegment, SourceSegment]
export type Highlighted = boolean
export type Text2 = string
export type CreateSessionOutcome = SessionCreated | SessionFailure
export type Acknowledged = true
export type Id2 = string
export type Status = 'loading' | 'accepted' | 'rejected'
export type Detail1 = 'brief' | 'detailed'
export type Documentid1 = 'strategisk-ledelse-v2'
export type Documentinstanceid = string
export type Language1 = 'nb' | 'en'
export type Heartbeatintervalms = 60000
export type Remainingms = number
export type Sessionhandle = string
export type Status1 = 'created'
export type Code1 = 'invalid-request' | 'unavailable' | 'capacity' | 'saved-unavailable'
export type Status2 = 'rejected'
export type Acknowledged1 = true
export type Detail2 = 'brief' | 'detailed'
export type Documentid2 = 'strategisk-ledelse-v2'
export type Language2 = 'nb' | 'en'
export type Documentid3 = string
export type Filename1 = string
export type Pagecount = number
export type Pagessha256 = string
export type Pdfsha256 = string
/**
 * @minItems 4
 * @maxItems 4
 */
export type Variants = [VariantRecord, VariantRecord, VariantRecord, VariantRecord]
export type Detail3 = 'brief' | 'detailed'
export type Language3 = 'nb' | 'en'
export type Sha256 = string
export type EndSessionOutcome = SessionEnded | SessionFailure
export type Status3 = 'ended'
export type Status4 = 'ok'
export type HeartbeatOutcome = SessionRenewed | SessionFailure
export type Status5 = 'renewed'
export type Documentid4 = string
export type Originallanguage1 = 'nb' | 'en'
/**
 * @minItems 1
 * @maxItems 500
 */
export type Pages = [SnapshotPage, ...SnapshotPage[]]
/**
 * @maxItems 100
 */
export type Excludedexcerpts = string[]
export type Physicalpage1 = number
export type Sourceeligible = boolean
export type Text3 = string
export type Pdfsha2561 = string
export type ReadSessionOutcome = SessionActive | SessionFailure
export type Status6 = 'active'
export type SummaryAttemptOutcome = SummaryStarted | SessionFailure
export type Attemptid = string
export type Status7 = 'loading'
/**
 * @minItems 1
 * @maxItems 60
 */
export type Blocks1 = [
  HeadingBlock | CandidateProse | CandidateList,
  ...(HeadingBlock | CandidateProse | CandidateList)[]
]
/**
 * @minItems 1
 * @maxItems 24
 */
export type Content3 = [TextRun, ...TextRun[]]
/**
 * @minItems 1
 * @maxItems 8
 */
export type References =
  | [CandidateReference]
  | [CandidateReference, CandidateReference]
  | [CandidateReference, CandidateReference, CandidateReference]
  | [CandidateReference, CandidateReference, CandidateReference, CandidateReference]
  | [CandidateReference, CandidateReference, CandidateReference, CandidateReference, CandidateReference]
  | [
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference
    ]
  | [
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference
    ]
  | [
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference
    ]
export type Excerpt = string
export type Physicalpage2 = number
export type Type3 = 'prose'
/**
 * @minItems 1
 * @maxItems 20
 */
export type Items1 =
  | [CandidateListItem]
  | [CandidateListItem, CandidateListItem]
  | [CandidateListItem, CandidateListItem, CandidateListItem]
  | [CandidateListItem, CandidateListItem, CandidateListItem, CandidateListItem]
  | [CandidateListItem, CandidateListItem, CandidateListItem, CandidateListItem, CandidateListItem]
  | [CandidateListItem, CandidateListItem, CandidateListItem, CandidateListItem, CandidateListItem, CandidateListItem]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
  | [
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem,
      CandidateListItem
    ]
/**
 * @minItems 1
 * @maxItems 24
 */
export type Content4 = [TextRun, ...TextRun[]]
/**
 * @minItems 1
 * @maxItems 8
 */
export type References1 =
  | [CandidateReference]
  | [CandidateReference, CandidateReference]
  | [CandidateReference, CandidateReference, CandidateReference]
  | [CandidateReference, CandidateReference, CandidateReference, CandidateReference]
  | [CandidateReference, CandidateReference, CandidateReference, CandidateReference, CandidateReference]
  | [
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference
    ]
  | [
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference
    ]
  | [
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference,
      CandidateReference
    ]
export type Type4 = 'list'
export type Detail4 = 'brief' | 'detailed'
export type Language4 = 'nb' | 'en'

export interface Contracts {
  AcceptedSummary: AcceptedSummary
  CreateSessionOutcome: CreateSessionOutcome
  CreateSessionRequest: CreateSessionRequest
  DemoManifest: DemoManifest
  EmptySessionRequest: EmptySessionRequest
  EndSessionOutcome: EndSessionOutcome
  HealthResponse: HealthResponse
  HeartbeatOutcome: HeartbeatOutcome
  PageSnapshot: PageSnapshot
  ReadSessionOutcome: ReadSessionOutcome
  SummaryAttemptOutcome: SummaryAttemptOutcome
  SummaryCandidate: SummaryCandidate
}
export interface AcceptedSummary {
  blocks: Blocks
  detail: Detail
  documentId: Documentid
  id: Id
  language: Language
  notices: Notices
  sources: Sources
}
export interface HeadingBlock {
  content: Content
  level: Level
  type: Type
}
export interface TextRun {
  emphasis: Emphasis
  text: Text
}
export interface AcceptedProse {
  content: Content1
  sourceIds: Sourceids
  type: Type1
}
export interface AcceptedList {
  items: Items
  type: Type2
}
export interface AcceptedListItem {
  content: Content2
  sourceIds: Sourceids1
}
export interface SummaryNotice {
  code: Code
  text: Text1
}
export interface AcceptedSource {
  fileName: Filename
  id: Id1
  match: Match
  originalLanguage: Originallanguage
  physicalPage: Physicalpage
  segments: Segments
}
export interface SourceSegment {
  highlighted: Highlighted
  text: Text2
}
export interface SessionCreated {
  session: SessionView
  sessionHandle: Sessionhandle
  status: Status1
}
export interface SessionView {
  acknowledged: Acknowledged
  attempt: AttemptState | null
  detail: Detail1
  documentId: Documentid1
  documentInstanceId: Documentinstanceid
  language: Language1
  lease: Lease
  summary: AcceptedSummary | null
}
export interface AttemptState {
  id: Id2
  status: Status
}
/**
 * Server-monotonic remaining duration at response construction, in milliseconds.
 */
export interface Lease {
  heartbeatIntervalMs: Heartbeatintervalms
  remainingMs: Remainingms
}
export interface SessionFailure {
  code: Code1
  status: Status2
}
export interface CreateSessionRequest {
  acknowledged: Acknowledged1
  detail: Detail2
  documentId: Documentid2
  language: Language2
}
export interface DemoManifest {
  documentId: Documentid3
  fileName: Filename1
  pageCount: Pagecount
  pagesSha256: Pagessha256
  pdfSha256: Pdfsha256
  variants: Variants
}
export interface VariantRecord {
  detail: Detail3
  language: Language3
  sha256: Sha256
}
/**
 * Text-free control intent; no settings, timestamps or completion payload.
 */
export interface EmptySessionRequest {}
export interface SessionEnded {
  status: Status3
}
export interface HealthResponse {
  status: Status4
}
export interface SessionRenewed {
  lease: Lease
  status: Status5
}
export interface PageSnapshot {
  documentId: Documentid4
  originalLanguage: Originallanguage1
  pages: Pages
  pdfSha256: Pdfsha2561
}
export interface SnapshotPage {
  excludedExcerpts: Excludedexcerpts
  physicalPage: Physicalpage1
  sourceEligible: Sourceeligible
  text: Text3
}
export interface SessionActive {
  session: SessionView
  status: Status6
}
export interface SummaryStarted {
  attemptId: Attemptid
  lease: Lease
  status: Status7
}
export interface SummaryCandidate {
  blocks: Blocks1
  detail: Detail4
  language: Language4
}
export interface CandidateProse {
  content: Content3
  references: References
  type: Type3
}
export interface CandidateReference {
  excerpt: Excerpt
  physicalPage: Physicalpage2
}
export interface CandidateList {
  items: Items1
  type: Type4
}
export interface CandidateListItem {
  content: Content4
  references: References1
}
