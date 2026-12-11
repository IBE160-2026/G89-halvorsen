// Generated from backend/app/contracts.py via schema.json. Do not edit.

export type Actualcount = number
/**
 * @minItems 1
 * @maxItems 10
 */
export type Cards =
  | [AcceptedFlashcard]
  | [AcceptedFlashcard, AcceptedFlashcard]
  | [AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard]
  | [AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard]
  | [AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard]
  | [AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard, AcceptedFlashcard]
  | [
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard
    ]
  | [
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard
    ]
  | [
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard
    ]
  | [
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard,
      AcceptedFlashcard
    ]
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
export type Text = string
export type Front = string
export type Id = string
export type Documentid = string
export type Id1 = string
export type Language = 'nb' | 'en'
/**
 * @minItems 1
 * @maxItems 8
 */
export type Notices =
  | [FlashcardNotice]
  | [FlashcardNotice, FlashcardNotice]
  | [FlashcardNotice, FlashcardNotice, FlashcardNotice]
  | [FlashcardNotice, FlashcardNotice, FlashcardNotice, FlashcardNotice]
  | [FlashcardNotice, FlashcardNotice, FlashcardNotice, FlashcardNotice, FlashcardNotice]
  | [FlashcardNotice, FlashcardNotice, FlashcardNotice, FlashcardNotice, FlashcardNotice, FlashcardNotice]
  | [
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice
    ]
  | [
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice,
      FlashcardNotice
    ]
export type Code =
  | 'saved-material'
  | 'location-not-factual-review'
  | 'limited-source-scope'
  | 'normalized-match'
  | 'excluded-text'
  | 'graphical-material'
  | 'reduced-set'
export type Text1 = string
/**
 * @minItems 1
 * @maxItems 80
 */
export type Sources = [AcceptedSource, ...AcceptedSource[]]
export type Filename = string
export type Id2 = string
export type Match = 'exact' | 'normalized'
export type Originallanguage = 'nb' | 'en' | 'und'
export type Physicalpage = number
/**
 * @minItems 1
 * @maxItems 3
 */
export type Segments = [SourceSegment] | [SourceSegment, SourceSegment] | [SourceSegment, SourceSegment, SourceSegment]
export type Highlighted = boolean
export type Text2 = string
export type Version = 1
export type Actualcount1 = number
export type Documentid1 = string
export type Id3 = string
export type Language1 = 'nb' | 'en'
/**
 * @minItems 1
 * @maxItems 8
 */
export type Notices1 =
  | [QuizNotice]
  | [QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice]
export type Code1 =
  | 'saved-material'
  | 'location-not-factual-review'
  | 'limited-source-scope'
  | 'normalized-match'
  | 'excluded-text'
  | 'graphical-material'
  | 'reduced-set'
export type Text3 = string
/**
 * @minItems 1
 * @maxItems 10
 */
export type Questions =
  | [AcceptedQuizQuestion]
  | [AcceptedQuizQuestion, AcceptedQuizQuestion]
  | [AcceptedQuizQuestion, AcceptedQuizQuestion, AcceptedQuizQuestion]
  | [AcceptedQuizQuestion, AcceptedQuizQuestion, AcceptedQuizQuestion, AcceptedQuizQuestion]
  | [AcceptedQuizQuestion, AcceptedQuizQuestion, AcceptedQuizQuestion, AcceptedQuizQuestion, AcceptedQuizQuestion]
  | [
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion
    ]
  | [
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion
    ]
  | [
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion
    ]
  | [
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion
    ]
  | [
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion,
      AcceptedQuizQuestion
    ]
export type Correctoptionindex = number
export type Explanation = string
export type Id4 = string
/**
 * @minItems 4
 * @maxItems 4
 */
export type Options = [string, string, string, string]
export type Question = string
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
/**
 * @minItems 1
 * @maxItems 80
 */
export type Sources1 = [AcceptedSource, ...AcceptedSource[]]
export type Version1 = 1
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
export type Text4 = string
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
export type Sourceids2 =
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
export type Sourceids3 =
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
export type Documentid2 = string
export type Id5 = string
export type Language2 = 'nb' | 'en'
/**
 * @minItems 1
 * @maxItems 8
 */
export type Notices2 =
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
export type Code2 =
  | 'saved-material'
  | 'location-not-factual-review'
  | 'limited-source-scope'
  | 'normalized-match'
  | 'excluded-text'
  | 'graphical-material'
export type Text5 = string
/**
 * @minItems 1
 * @maxItems 3200
 */
export type Sources2 = [AcceptedSource, ...AcceptedSource[]]
export type CreateSessionOutcome = SessionCreated | SessionFailure
export type Acknowledged = true
export type Code3 =
  | (
      | 'setup-required'
      | 'context-limit'
      | 'cost-limit'
      | 'accounting'
      | 'service-failed'
      | 'timeout'
      | 'invalid-result'
      | 'stale'
      | 'cancelled'
    )
  | null
export type Id6 = string
export type Status = 'loading' | 'accepted' | 'rejected'
export type Detail1 = 'brief' | 'detailed'
export type Documentid3 = string
export type Documentinstanceid = string
export type Code4 =
  | ('saved-unavailable' | 'saved-invalid' | 'operation-failed')
  | (
      | 'setup-required'
      | 'context-limit'
      | 'cost-limit'
      | 'accounting'
      | 'service-failed'
      | 'timeout'
      | 'invalid-result'
      | 'stale'
      | 'cancelled'
    )
  | null
export type Id7 = string
export type Status1 = 'loading' | 'accepted' | 'rejected'
export type Language3 = 'nb' | 'en'
export type Heartbeatintervalms = 60000
export type Remainingms = number
export type Code5 =
  | ('saved-unavailable' | 'saved-invalid' | 'operation-failed')
  | (
      | 'setup-required'
      | 'context-limit'
      | 'cost-limit'
      | 'accounting'
      | 'service-failed'
      | 'timeout'
      | 'invalid-result'
      | 'stale'
      | 'cancelled'
    )
  | null
export type Id8 = string
export type Status2 = 'loading' | 'accepted' | 'rejected'
export type Sessionhandle = string
export type Status3 = 'created'
export type Code6 = 'invalid-request' | 'unavailable' | 'capacity' | 'saved-unavailable' | 'busy' | 'setup-required'
export type Status4 = 'rejected'
export type Acknowledged1 = true
export type Detail2 = 'brief' | 'detailed'
export type Documentid4 = 'strategisk-ledelse-v2'
export type Language4 = 'nb' | 'en'
export type Documentid5 = string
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
export type Language5 = 'nb' | 'en'
export type Sha256 = string
export type EndSessionOutcome = SessionEnded | SessionFailure
export type Status5 = 'ended'
export type FlashcardAttemptOutcome = FlashcardStarted | SessionFailure
export type Attemptid = string
export type Status6 = 'loading'
/**
 * @minItems 1
 * @maxItems 10
 */
export type Cards1 =
  | [FlashcardCandidateItem]
  | [FlashcardCandidateItem, FlashcardCandidateItem]
  | [FlashcardCandidateItem, FlashcardCandidateItem, FlashcardCandidateItem]
  | [FlashcardCandidateItem, FlashcardCandidateItem, FlashcardCandidateItem, FlashcardCandidateItem]
  | [
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem
    ]
  | [
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem
    ]
  | [
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem
    ]
  | [
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem
    ]
  | [
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem
    ]
  | [
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem,
      FlashcardCandidateItem
    ]
export type Answer = string
export type Front1 = string
/**
 * @minItems 1
 * @maxItems 8
 */
export type References =
  | [FlashcardReference]
  | [FlashcardReference, FlashcardReference]
  | [FlashcardReference, FlashcardReference, FlashcardReference]
  | [FlashcardReference, FlashcardReference, FlashcardReference, FlashcardReference]
  | [FlashcardReference, FlashcardReference, FlashcardReference, FlashcardReference, FlashcardReference]
  | [
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference
    ]
  | [
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference
    ]
  | [
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference,
      FlashcardReference
    ]
export type Excerpt = string
export type Physicalpage1 = number
export type Language6 = 'nb' | 'en'
export type Version2 = 1
export type FlashcardLoadOutcome = FlashcardAccepted | FlashcardUnavailable | FlashcardInvalid
export type Status7 = 'accepted'
export type Code7 = 'saved-unavailable'
export type Status8 = 'unavailable'
export type Code8 = 'saved-invalid'
export type Status9 = 'invalid'
export type Documentid6 = string
export type Pagessha2561 = string
export type Pdfsha2561 = string
/**
 * @minItems 2
 * @maxItems 2
 */
export type Variants1 = [FlashcardVariantRecord, FlashcardVariantRecord]
export type Language7 = 'nb' | 'en'
export type Sha2561 = string
export type Version3 = 1
export type Intentid = string
export type Sourceattemptid = string
export type Status10 = 'ok'
export type HeartbeatOutcome = SessionRenewed | SessionFailure
export type Status11 = 'renewed'
export type Documentid7 = string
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
export type Physicalpage2 = number
export type Sourceeligible = boolean
export type Text6 = string
export type Pdfsha2562 = string
export type PreparationControlOutcome = PreparationStatus | PreparationFailure
export type Attemptid1 = string
export type Code9 =
  | (
      | 'invalid-request'
      | 'unavailable'
      | 'busy'
      | 'capacity'
      | 'input-limit'
      | 'unsupported'
      | 'protected'
      | 'damaged'
      | 'decode'
      | 'page-limit'
      | 'text-limit'
      | 'ipc'
      | 'timeout'
      | 'memory'
      | 'monitor'
      | 'worker'
      | 'cancelled'
      | 'cleanup'
      | 'source-mismatch'
      | 'incomplete'
      | 'insufficient-text'
      | 'unreliable-text'
      | 'retained-limit'
    )
  | null
export type Code10 = 'excluded-text' | 'graphical-material'
/**
 * @minItems 1
 * @maxItems 50
 */
export type Pages1 = [number, ...number[]]
export type Text7 = string
/**
 * @maxItems 100
 */
export type Notices3 = PreparationNotice[]
export type Pagecount1 = number | null
export type Phase =
  'registered' | 'checking' | 'extracting' | 'assessing' | 'complete' | 'source-ready' | 'failed' | 'cancelled'
export type Receivedbytes = number
export type Recovery = string | null
export type Status12 = 'preparation'
export type Code11 =
  | 'invalid-request'
  | 'unavailable'
  | 'busy'
  | 'capacity'
  | 'input-limit'
  | 'unsupported'
  | 'protected'
  | 'damaged'
  | 'decode'
  | 'page-limit'
  | 'text-limit'
  | 'ipc'
  | 'timeout'
  | 'memory'
  | 'monitor'
  | 'worker'
  | 'cancelled'
  | 'cleanup'
  | 'source-mismatch'
  | 'incomplete'
  | 'insufficient-text'
  | 'unreliable-text'
  | 'retained-limit'
export type Status13 = 'failed'
export type Acknowledged2 = true
export type Detail4 = 'brief' | 'detailed'
export type Language8 = 'nb' | 'en'
export type Sourcesha256 = string
export type PreparationRegistrationOutcome = PreparationRegistered | PreparationFailure
export type Attemptid2 = string
export type Documentinstanceid1 = string
export type Sessionhandle1 = string
export type Status14 = 'registered'
export type Uploadlimitbytes = 10485760
export type Uploadremainingms = number
export type QuizAttemptOutcome = QuizStarted | SessionFailure
export type Attemptid3 = string
export type Status15 = 'loading'
export type Language9 = 'nb' | 'en'
/**
 * @minItems 1
 * @maxItems 10
 */
export type Questions1 =
  | [QuizQuestionCandidate]
  | [QuizQuestionCandidate, QuizQuestionCandidate]
  | [QuizQuestionCandidate, QuizQuestionCandidate, QuizQuestionCandidate]
  | [QuizQuestionCandidate, QuizQuestionCandidate, QuizQuestionCandidate, QuizQuestionCandidate]
  | [QuizQuestionCandidate, QuizQuestionCandidate, QuizQuestionCandidate, QuizQuestionCandidate, QuizQuestionCandidate]
  | [
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate
    ]
  | [
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate
    ]
  | [
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate
    ]
  | [
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate
    ]
  | [
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate,
      QuizQuestionCandidate
    ]
export type Correctoptionindex1 = number
export type Explanation1 = string
/**
 * @minItems 4
 * @maxItems 4
 */
export type Options1 = [string, string, string, string]
export type Question1 = string
/**
 * @minItems 1
 * @maxItems 8
 */
export type References1 =
  | [QuizReference]
  | [QuizReference, QuizReference]
  | [QuizReference, QuizReference, QuizReference]
  | [QuizReference, QuizReference, QuizReference, QuizReference]
  | [QuizReference, QuizReference, QuizReference, QuizReference, QuizReference]
  | [QuizReference, QuizReference, QuizReference, QuizReference, QuizReference, QuizReference]
  | [QuizReference, QuizReference, QuizReference, QuizReference, QuizReference, QuizReference, QuizReference]
  | [
      QuizReference,
      QuizReference,
      QuizReference,
      QuizReference,
      QuizReference,
      QuizReference,
      QuizReference,
      QuizReference
    ]
export type Excerpt1 = string
export type Physicalpage3 = number
export type Version4 = 1
export type QuizLoadOutcome = QuizAccepted | QuizUnavailable | QuizInvalid
export type Status16 = 'accepted'
export type Code12 = 'saved-unavailable'
export type Status17 = 'unavailable'
export type Code13 = 'saved-invalid'
export type Status18 = 'invalid'
export type Documentid8 = string
export type Pagessha2562 = string
export type Pdfsha2563 = string
/**
 * @minItems 2
 * @maxItems 2
 */
export type Variants2 = [QuizVariantRecord, QuizVariantRecord]
export type Language10 = 'nb' | 'en'
export type Sha2562 = string
export type Version5 = 1
export type ReadSessionOutcome = SessionActive | SessionFailure
export type Status19 = 'active'
export type Startup = 'saved' | 'own-pdf'
export type SummaryAttemptOutcome = SummaryStarted | SessionFailure
export type Attemptid4 = string
export type Status20 = 'loading'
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
export type References2 =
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
export type Excerpt2 = string
export type Physicalpage4 = number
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
export type References3 =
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
export type Detail5 = 'brief' | 'detailed'
export type Language11 = 'nb' | 'en'

export interface Contracts {
  AcceptedFlashcards: AcceptedFlashcards
  AcceptedQuiz: AcceptedQuiz
  AcceptedSummary: AcceptedSummary
  CreateSessionOutcome: CreateSessionOutcome
  CreateSessionRequest: CreateSessionRequest
  DemoManifest: DemoManifest
  EmptySessionRequest: EmptySessionRequest
  EndSessionOutcome: EndSessionOutcome
  FlashcardAttemptOutcome: FlashcardAttemptOutcome
  FlashcardCandidate: FlashcardCandidate
  FlashcardLoadOutcome: FlashcardLoadOutcome
  FlashcardManifest: FlashcardManifest
  GenerationIntent: GenerationIntent
  HealthResponse: HealthResponse
  HeartbeatOutcome: HeartbeatOutcome
  PageSnapshot: PageSnapshot
  PreparationControlOutcome: PreparationControlOutcome
  PreparationRegistration: PreparationRegistration
  PreparationRegistrationOutcome: PreparationRegistrationOutcome
  QuizAttemptOutcome: QuizAttemptOutcome
  QuizCandidate: QuizCandidate
  QuizLoadOutcome: QuizLoadOutcome
  QuizManifest: QuizManifest
  ReadSessionOutcome: ReadSessionOutcome
  StartupCapability: StartupCapability
  SummaryAttemptOutcome: SummaryAttemptOutcome
  SummaryCandidate: SummaryCandidate
}
export interface AcceptedFlashcards {
  actualCount: Actualcount
  cards: Cards
  documentId: Documentid
  id: Id1
  language: Language
  notices: Notices
  sources: Sources
  version: Version
}
export interface AcceptedFlashcard {
  answer: AcceptedFlashcardAnswer
  front: Front
  id: Id
}
export interface AcceptedFlashcardAnswer {
  sourceIds: Sourceids
  text: Text
}
export interface FlashcardNotice {
  code: Code
  text: Text1
}
export interface AcceptedSource {
  fileName: Filename
  id: Id2
  match: Match
  originalLanguage: Originallanguage
  physicalPage: Physicalpage
  segments: Segments
}
export interface SourceSegment {
  highlighted: Highlighted
  text: Text2
}
export interface AcceptedQuiz {
  actualCount: Actualcount1
  documentId: Documentid1
  id: Id3
  language: Language1
  notices: Notices1
  questions: Questions
  sources: Sources1
  version: Version1
}
export interface QuizNotice {
  code: Code1
  text: Text3
}
export interface AcceptedQuizQuestion {
  correctOptionIndex: Correctoptionindex
  explanation: Explanation
  id: Id4
  options: Options
  question: Question
  sourceIds: Sourceids1
}
export interface AcceptedSummary {
  blocks: Blocks
  detail: Detail
  documentId: Documentid2
  id: Id5
  language: Language2
  notices: Notices2
  sources: Sources2
}
export interface HeadingBlock {
  content: Content
  level: Level
  type: Type
}
export interface TextRun {
  emphasis: Emphasis
  text: Text4
}
export interface AcceptedProse {
  content: Content1
  sourceIds: Sourceids2
  type: Type1
}
export interface AcceptedList {
  items: Items
  type: Type2
}
export interface AcceptedListItem {
  content: Content2
  sourceIds: Sourceids3
}
export interface SummaryNotice {
  code: Code2
  text: Text5
}
export interface SessionCreated {
  session: SessionView
  sessionHandle: Sessionhandle
  status: Status3
}
export interface SessionView {
  acknowledged: Acknowledged
  attempt: AttemptState | null
  detail: Detail1
  documentId: Documentid3
  documentInstanceId: Documentinstanceid
  flashcardAttempt: FlashcardAttemptState | null
  flashcards: AcceptedFlashcards | null
  generationIntents: Generationintents
  language: Language3
  lease: Lease
  quiz: AcceptedQuiz | null
  quizAttempt: QuizAttemptState | null
  summary: AcceptedSummary | null
}
export interface AttemptState {
  code: Code3
  id: Id6
  status: Status
}
export interface FlashcardAttemptState {
  code: Code4
  id: Id7
  status: Status1
}
export interface Generationintents {
  [k: string]: string
}
/**
 * Server-monotonic remaining duration at response construction, in milliseconds.
 */
export interface Lease {
  heartbeatIntervalMs: Heartbeatintervalms
  remainingMs: Remainingms
}
export interface QuizAttemptState {
  code: Code5
  id: Id8
  status: Status2
}
export interface SessionFailure {
  code: Code6
  status: Status4
}
export interface CreateSessionRequest {
  acknowledged: Acknowledged1
  detail: Detail2
  documentId: Documentid4
  language: Language4
}
export interface DemoManifest {
  documentId: Documentid5
  fileName: Filename1
  pageCount: Pagecount
  pagesSha256: Pagessha256
  pdfSha256: Pdfsha256
  variants: Variants
}
export interface VariantRecord {
  detail: Detail3
  language: Language5
  sha256: Sha256
}
/**
 * Text-free control intent; no settings, timestamps or completion payload.
 */
export interface EmptySessionRequest {}
export interface SessionEnded {
  status: Status5
}
export interface FlashcardStarted {
  attemptId: Attemptid
  lease: Lease
  status: Status6
}
export interface FlashcardCandidate {
  cards: Cards1
  language: Language6
  version: Version2
}
export interface FlashcardCandidateItem {
  answer: Answer
  front: Front1
  references: References
}
export interface FlashcardReference {
  excerpt: Excerpt
  physicalPage: Physicalpage1
}
export interface FlashcardAccepted {
  flashcards: AcceptedFlashcards
  status: Status7
}
export interface FlashcardUnavailable {
  code: Code7
  status: Status8
}
export interface FlashcardInvalid {
  code: Code8
  status: Status9
}
export interface FlashcardManifest {
  documentId: Documentid6
  pagesSha256: Pagessha2561
  pdfSha256: Pdfsha2561
  variants: Variants1
  version: Version3
}
export interface FlashcardVariantRecord {
  language: Language7
  sha256: Sha2561
}
/**
 * Current server-issued intent binds one function to its retained source.
 */
export interface GenerationIntent {
  intentId: Intentid
  sourceAttemptId: Sourceattemptid
}
export interface HealthResponse {
  status: Status10
}
export interface SessionRenewed {
  lease: Lease
  status: Status11
}
export interface PageSnapshot {
  documentId: Documentid7
  originalLanguage: Originallanguage1
  pages: Pages
  pdfSha256: Pdfsha2562
}
export interface SnapshotPage {
  excludedExcerpts: Excludedexcerpts
  physicalPage: Physicalpage2
  sourceEligible: Sourceeligible
  text: Text6
}
export interface PreparationStatus {
  attemptId: Attemptid1
  code: Code9
  lease: Lease
  notices: Notices3
  pageCount: Pagecount1
  phase: Phase
  receivedBytes: Receivedbytes
  recovery: Recovery
  status: Status12
}
export interface PreparationNotice {
  code: Code10
  pages: Pages1
  text: Text7
}
export interface PreparationFailure {
  code: Code11
  status: Status13
}
export interface PreparationRegistration {
  acknowledged: Acknowledged2
  detail: Detail4
  language: Language8
  sourceSha256: Sourcesha256
}
export interface PreparationRegistered {
  attemptId: Attemptid2
  documentInstanceId: Documentinstanceid1
  lease: Lease
  sessionHandle: Sessionhandle1
  status: Status14
  uploadLimitBytes: Uploadlimitbytes
  uploadRemainingMs: Uploadremainingms
}
export interface QuizStarted {
  attemptId: Attemptid3
  lease: Lease
  status: Status15
}
export interface QuizCandidate {
  language: Language9
  questions: Questions1
  version: Version4
}
export interface QuizQuestionCandidate {
  correctOptionIndex: Correctoptionindex1
  explanation: Explanation1
  options: Options1
  question: Question1
  references: References1
}
export interface QuizReference {
  excerpt: Excerpt1
  physicalPage: Physicalpage3
}
export interface QuizAccepted {
  quiz: AcceptedQuiz
  status: Status16
}
export interface QuizUnavailable {
  code: Code12
  status: Status17
}
export interface QuizInvalid {
  code: Code13
  status: Status18
}
export interface QuizManifest {
  documentId: Documentid8
  pagesSha256: Pagessha2562
  pdfSha256: Pdfsha2563
  variants: Variants2
  version: Version5
}
export interface QuizVariantRecord {
  language: Language10
  sha256: Sha2562
}
export interface SessionActive {
  session: SessionView
  status: Status19
}
/**
 * Advisory UI selection only; grants no admission or transfer authority.
 */
export interface StartupCapability {
  startup: Startup
}
export interface SummaryStarted {
  attemptId: Attemptid4
  lease: Lease
  status: Status20
}
export interface SummaryCandidate {
  blocks: Blocks1
  detail: Detail5
  language: Language11
}
export interface CandidateProse {
  content: Content3
  references: References2
  type: Type3
}
export interface CandidateReference {
  excerpt: Excerpt2
  physicalPage: Physicalpage4
}
export interface CandidateList {
  items: Items1
  type: Type4
}
export interface CandidateListItem {
  content: Content4
  references: References3
}
