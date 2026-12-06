// Generated from backend/app/contracts.py via schema.json. Do not edit.

export type Actualcount = number
export type Documentid = string
export type Id = string
export type Language = 'nb' | 'en'
/**
 * @minItems 1
 * @maxItems 8
 */
export type Notices =
  | [QuizNotice]
  | [QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice]
  | [QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice, QuizNotice]
export type Code =
  'saved-material' | 'location-not-factual-review' | 'limited-source-scope' | 'normalized-match' | 'reduced-set'
export type Text = string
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
export type Id1 = string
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
export type Sourceids =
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
export type Sources = [AcceptedSource, ...AcceptedSource[]]
export type Filename = string
export type Id2 = string
export type Match = 'exact' | 'normalized'
export type Originallanguage = 'nb' | 'en'
export type Physicalpage = number
/**
 * @minItems 1
 * @maxItems 3
 */
export type Segments = [SourceSegment] | [SourceSegment, SourceSegment] | [SourceSegment, SourceSegment, SourceSegment]
export type Highlighted = boolean
export type Text1 = string
export type Version = 1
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
export type Text2 = string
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
export type Sourceids1 =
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
export type Sourceids2 =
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
export type Documentid1 = string
export type Id3 = string
export type Language1 = 'nb' | 'en'
/**
 * @minItems 1
 * @maxItems 8
 */
export type Notices1 =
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
export type Code1 = 'saved-material' | 'location-not-factual-review' | 'limited-source-scope' | 'normalized-match'
export type Text3 = string
/**
 * @minItems 1
 * @maxItems 3200
 */
export type Sources1 = [AcceptedSource, ...AcceptedSource[]]
export type CreateSessionOutcome = SessionCreated | SessionFailure
export type Acknowledged = true
export type Id4 = string
export type Status = 'loading' | 'accepted' | 'rejected'
export type Detail1 = 'brief' | 'detailed'
export type Documentid2 = 'strategisk-ledelse-v2'
export type Documentinstanceid = string
export type Language2 = 'nb' | 'en'
export type Heartbeatintervalms = 60000
export type Remainingms = number
export type Code2 = ('saved-unavailable' | 'saved-invalid' | 'operation-failed') | null
export type Id5 = string
export type Status1 = 'loading' | 'accepted' | 'rejected'
export type Sessionhandle = string
export type Status2 = 'created'
export type Code3 = 'invalid-request' | 'unavailable' | 'capacity' | 'saved-unavailable'
export type Status3 = 'rejected'
export type Acknowledged1 = true
export type Detail2 = 'brief' | 'detailed'
export type Documentid3 = 'strategisk-ledelse-v2'
export type Language3 = 'nb' | 'en'
export type Documentid4 = string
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
export type Language4 = 'nb' | 'en'
export type Sha256 = string
export type EndSessionOutcome = SessionEnded | SessionFailure
export type Status4 = 'ended'
export type Status5 = 'ok'
export type HeartbeatOutcome = SessionRenewed | SessionFailure
export type Status6 = 'renewed'
export type Documentid5 = string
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
export type Text4 = string
export type Pdfsha2561 = string
export type QuizAttemptOutcome = QuizStarted | SessionFailure
export type Attemptid = string
export type Status7 = 'loading'
export type Language5 = 'nb' | 'en'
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
export type References =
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
export type Excerpt = string
export type Physicalpage2 = number
export type Version1 = 1
export type QuizLoadOutcome = QuizAccepted | QuizUnavailable | QuizInvalid
export type Status8 = 'accepted'
export type Code4 = 'saved-unavailable'
export type Status9 = 'unavailable'
export type Code5 = 'saved-invalid'
export type Status10 = 'invalid'
export type Documentid6 = string
export type Pagessha2561 = string
export type Pdfsha2562 = string
/**
 * @minItems 2
 * @maxItems 2
 */
export type Variants1 = [QuizVariantRecord, QuizVariantRecord]
export type Language6 = 'nb' | 'en'
export type Sha2561 = string
export type Version2 = 1
export type ReadSessionOutcome = SessionActive | SessionFailure
export type Status11 = 'active'
export type SummaryAttemptOutcome = SummaryStarted | SessionFailure
export type Attemptid1 = string
export type Status12 = 'loading'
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
export type Excerpt1 = string
export type Physicalpage3 = number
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
export type Type4 = 'list'
export type Detail4 = 'brief' | 'detailed'
export type Language7 = 'nb' | 'en'

export interface Contracts {
  AcceptedQuiz: AcceptedQuiz
  AcceptedSummary: AcceptedSummary
  CreateSessionOutcome: CreateSessionOutcome
  CreateSessionRequest: CreateSessionRequest
  DemoManifest: DemoManifest
  EmptySessionRequest: EmptySessionRequest
  EndSessionOutcome: EndSessionOutcome
  HealthResponse: HealthResponse
  HeartbeatOutcome: HeartbeatOutcome
  PageSnapshot: PageSnapshot
  QuizAttemptOutcome: QuizAttemptOutcome
  QuizCandidate: QuizCandidate
  QuizLoadOutcome: QuizLoadOutcome
  QuizManifest: QuizManifest
  ReadSessionOutcome: ReadSessionOutcome
  SummaryAttemptOutcome: SummaryAttemptOutcome
  SummaryCandidate: SummaryCandidate
}
export interface AcceptedQuiz {
  actualCount: Actualcount
  documentId: Documentid
  id: Id
  language: Language
  notices: Notices
  questions: Questions
  sources: Sources
  version: Version
}
export interface QuizNotice {
  code: Code
  text: Text
}
export interface AcceptedQuizQuestion {
  correctOptionIndex: Correctoptionindex
  explanation: Explanation
  id: Id1
  options: Options
  question: Question
  sourceIds: Sourceids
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
  text: Text1
}
export interface AcceptedSummary {
  blocks: Blocks
  detail: Detail
  documentId: Documentid1
  id: Id3
  language: Language1
  notices: Notices1
  sources: Sources1
}
export interface HeadingBlock {
  content: Content
  level: Level
  type: Type
}
export interface TextRun {
  emphasis: Emphasis
  text: Text2
}
export interface AcceptedProse {
  content: Content1
  sourceIds: Sourceids1
  type: Type1
}
export interface AcceptedList {
  items: Items
  type: Type2
}
export interface AcceptedListItem {
  content: Content2
  sourceIds: Sourceids2
}
export interface SummaryNotice {
  code: Code1
  text: Text3
}
export interface SessionCreated {
  session: SessionView
  sessionHandle: Sessionhandle
  status: Status2
}
export interface SessionView {
  acknowledged: Acknowledged
  attempt: AttemptState | null
  detail: Detail1
  documentId: Documentid2
  documentInstanceId: Documentinstanceid
  language: Language2
  lease: Lease
  quiz: AcceptedQuiz | null
  quizAttempt: QuizAttemptState | null
  summary: AcceptedSummary | null
}
export interface AttemptState {
  id: Id4
  status: Status
}
/**
 * Server-monotonic remaining duration at response construction, in milliseconds.
 */
export interface Lease {
  heartbeatIntervalMs: Heartbeatintervalms
  remainingMs: Remainingms
}
export interface QuizAttemptState {
  code: Code2
  id: Id5
  status: Status1
}
export interface SessionFailure {
  code: Code3
  status: Status3
}
export interface CreateSessionRequest {
  acknowledged: Acknowledged1
  detail: Detail2
  documentId: Documentid3
  language: Language3
}
export interface DemoManifest {
  documentId: Documentid4
  fileName: Filename1
  pageCount: Pagecount
  pagesSha256: Pagessha256
  pdfSha256: Pdfsha256
  variants: Variants
}
export interface VariantRecord {
  detail: Detail3
  language: Language4
  sha256: Sha256
}
/**
 * Text-free control intent; no settings, timestamps or completion payload.
 */
export interface EmptySessionRequest {}
export interface SessionEnded {
  status: Status4
}
export interface HealthResponse {
  status: Status5
}
export interface SessionRenewed {
  lease: Lease
  status: Status6
}
export interface PageSnapshot {
  documentId: Documentid5
  originalLanguage: Originallanguage1
  pages: Pages
  pdfSha256: Pdfsha2561
}
export interface SnapshotPage {
  excludedExcerpts: Excludedexcerpts
  physicalPage: Physicalpage1
  sourceEligible: Sourceeligible
  text: Text4
}
export interface QuizStarted {
  attemptId: Attemptid
  lease: Lease
  status: Status7
}
export interface QuizCandidate {
  language: Language5
  questions: Questions1
  version: Version1
}
export interface QuizQuestionCandidate {
  correctOptionIndex: Correctoptionindex1
  explanation: Explanation1
  options: Options1
  question: Question1
  references: References
}
export interface QuizReference {
  excerpt: Excerpt
  physicalPage: Physicalpage2
}
export interface QuizAccepted {
  quiz: AcceptedQuiz
  status: Status8
}
export interface QuizUnavailable {
  code: Code4
  status: Status9
}
export interface QuizInvalid {
  code: Code5
  status: Status10
}
export interface QuizManifest {
  documentId: Documentid6
  pagesSha256: Pagessha2561
  pdfSha256: Pdfsha2562
  variants: Variants1
  version: Version2
}
export interface QuizVariantRecord {
  language: Language6
  sha256: Sha2561
}
export interface SessionActive {
  session: SessionView
  status: Status11
}
export interface SummaryStarted {
  attemptId: Attemptid1
  lease: Lease
  status: Status12
}
export interface SummaryCandidate {
  blocks: Blocks1
  detail: Detail4
  language: Language7
}
export interface CandidateProse {
  content: Content3
  references: References1
  type: Type3
}
export interface CandidateReference {
  excerpt: Excerpt1
  physicalPage: Physicalpage3
}
export interface CandidateList {
  items: Items1
  type: Type4
}
export interface CandidateListItem {
  content: Content4
  references: References2
}
