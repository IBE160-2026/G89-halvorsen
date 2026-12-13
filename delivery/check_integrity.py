"""Explicit public-metadata checks; no app imports, private reads or broad scan."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = '_bmad-output/planning-artifacts/epics.md'
SOURCE_REVISION = 'fd7e33f10729e3ce580cc4bba31628181bc230cd'
LOCAL_SOURCE_TREE = 'a85c15971ad8c62640a4efd18ca0a307c14b4371'
WORKFLOW_CHECKPOINT = '6e3310de23e5b01369554b56c4456698ccd38b4c'
DEMO_SHA256 = '5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084'
EXPECTED = {'FR': 42, 'NFR': 5, 'AR': 31, 'SR': 4, 'EV': 9, 'UX': 25}
DOCUMENTS = ('delivery/README.md', 'delivery/requirements.md', 'delivery/reflection.md', 'delivery/verification.md')
BLOCK_STATUSES = ('blocked', 'unverified', 'unverified', 'unverified', 'unverified', 'blocked', 'blocked')
# Fixed reviewed inventories: metadata cannot authorize additional file reads.
SOURCE_FILES = frozenset(('.dockerignore', 'Dockerfile', 'backend/app/__init__.py', 'backend/app/budget.py', 'backend/app/container_entry.py', 'backend/app/contracts.py', 'backend/app/demo_assets.py', 'backend/app/flashcard_assets.py', 'backend/app/flashcard_validation.py', 'backend/app/generation.py', 'backend/app/main.py', 'backend/app/pdf_ipc.py', 'backend/app/pdf_jobs.py', 'backend/app/pdf_scratch.py', 'backend/app/pdf_worker.py', 'backend/app/preflight.py', 'backend/app/preparation.py', 'backend/app/provider_config.py', 'backend/app/quiz_assets.py', 'backend/app/quiz_validation.py', 'backend/app/sessions.py', 'backend/app/source_policy.py', 'backend/app/summary_validation.py', 'demo/assets/flashcard-manifest.json', 'demo/assets/flashcards/en.json', 'demo/assets/flashcards/nb.json', 'demo/assets/manifest.json', 'demo/assets/pages.json', 'demo/assets/quiz-manifest.json', 'demo/assets/quizzes/en.json', 'demo/assets/quizzes/nb.json', 'demo/assets/source.pdf', 'demo/assets/summaries/en-brief.json', 'demo/assets/summaries/en-detailed.json', 'demo/assets/summaries/nb-brief.json', 'demo/assets/summaries/nb-detailed.json', 'frontend/.npmrc', 'frontend/index.html', 'frontend/package-lock.json', 'frontend/package.json', 'frontend/src/App.css', 'frontend/src/App.tsx', 'frontend/src/api/client.ts', 'frontend/src/api/schema.json', 'frontend/src/api/types.ts', 'frontend/src/api/validate.ts', 'frontend/src/assets/brand.svg', 'frontend/src/components/Flashcards.tsx', 'frontend/src/components/Home.tsx', 'frontend/src/components/NewSessionDialog.tsx', 'frontend/src/components/Quiz.tsx', 'frontend/src/components/SourcePanel.tsx', 'frontend/src/components/StudyStatus.tsx', 'frontend/src/components/Summary.tsx', 'frontend/src/index.css', 'frontend/src/main.tsx', 'frontend/src/study/demoDocument.ts', 'frontend/src/study/useStudySession.ts', 'frontend/tsconfig.app.json', 'frontend/tsconfig.json', 'frontend/tsconfig.node.json', 'frontend/vite.config.ts', 'pyproject.toml', 'uv.lock'))
CONFIGURATION_FILES = frozenset(('.node-version', '.python-version', 'compose.yaml', 'deployment/container-baseline.json', 'deployment/context-files.json', 'scripts/docker_demo.py', 'scripts/smoke_bootstrap.py'))
BUILT_FILES = frozenset(('frontend/dist/assets/index-Cw0dBJeI.js', 'frontend/dist/assets/index-DFzIeBAV.css', 'frontend/dist/index.html'))
EVIDENCE_FILES = frozenset(('_bmad-output/implementation-artifacts/deferred-work.md', '_bmad-output/implementation-artifacts/demo-document-approval-2026-12-03.md', '_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md', '_bmad-output/implementation-artifacts/spec-4-8-fix-vertex-response-schema.md', '_bmad-output/implementation-artifacts/spec-flashcards-stable-width.md', '_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md', '_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md', '_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md', '_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md', '_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md', '_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md', '_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md', '_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md', '_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md', '_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md', '_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md', '_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md', '_bmad-output/planning-artifacts/architecture/architecture-G89-halvorsen-2026-11-26/ARCHITECTURE-SPINE.md', '_bmad-output/planning-artifacts/architecture/technology.md', '_bmad-output/planning-artifacts/epics.md', 'backend/app/preflight.py', 'demo/review/flashcard-quality.md', 'demo/review/permissions.md', 'demo/review/quality.md', 'demo/review/quiz-quality.md', 'evaluation/epic-4/full-evaluation-results.json', 'evaluation/epic-4/full-evaluation.md', 'evaluation/epic-4/protocol.md', 'evaluation/epic-4/readiness.md'))
PUBLIC_FILES = frozenset(('.dockerignore', '.node-version', '.python-version', 'Dockerfile', 'README.md', '_bmad-output/implementation-artifacts/deferred-work.md', '_bmad-output/implementation-artifacts/demo-document-approval-2026-12-03.md', '_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md', '_bmad-output/implementation-artifacts/spec-4-8-fix-vertex-response-schema.md', '_bmad-output/implementation-artifacts/spec-flashcards-stable-width.md', '_bmad-output/implementation-artifacts/story-1-2-verification-2026-12-03.md', '_bmad-output/implementation-artifacts/story-1-3-verification-2026-12-03.md', '_bmad-output/implementation-artifacts/story-1-4-verification-2026-12-04.md', '_bmad-output/implementation-artifacts/story-1-5-verification-2026-12-04.md', '_bmad-output/implementation-artifacts/story-1-6-verification-2026-12-04.md', '_bmad-output/implementation-artifacts/story-2-1-verification-2026-12-05.md', '_bmad-output/implementation-artifacts/story-2-2-verification-2026-12-06.md', '_bmad-output/implementation-artifacts/story-2-3-verification-2026-12-06.md', '_bmad-output/implementation-artifacts/story-3-1-verification-2026-12-07.md', '_bmad-output/implementation-artifacts/story-3-2-verification-2026-12-07.md', '_bmad-output/implementation-artifacts/story-4-1-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-2-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-3-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-5-verification-2026-12-09.md', '_bmad-output/implementation-artifacts/story-4-6-verification-2026-12-11.md', '_bmad-output/implementation-artifacts/story-4-7-verification-2026-12-11.md', '_bmad-output/planning-artifacts/architecture/architecture-G89-halvorsen-2026-11-26/ARCHITECTURE-SPINE.md', '_bmad-output/planning-artifacts/architecture/technology.md', '_bmad-output/planning-artifacts/epics.md', 'backend/app/__init__.py', 'backend/app/budget.py', 'backend/app/container_entry.py', 'backend/app/contracts.py', 'backend/app/demo_assets.py', 'backend/app/flashcard_assets.py', 'backend/app/flashcard_validation.py', 'backend/app/generation.py', 'backend/app/main.py', 'backend/app/pdf_ipc.py', 'backend/app/pdf_jobs.py', 'backend/app/pdf_scratch.py', 'backend/app/pdf_worker.py', 'backend/app/preflight.py', 'backend/app/preparation.py', 'backend/app/provider_config.py', 'backend/app/quiz_assets.py', 'backend/app/quiz_validation.py', 'backend/app/sessions.py', 'backend/app/source_policy.py', 'backend/app/summary_validation.py', 'compose.yaml', 'delivery/README.md', 'delivery/check_integrity.py', 'delivery/identity.json', 'delivery/reflection.md', 'delivery/requirements.json', 'delivery/requirements.md', 'delivery/verification.md', 'delivery/verify_local.py', 'demo/assets/flashcard-manifest.json', 'demo/assets/flashcards/en.json', 'demo/assets/flashcards/nb.json', 'demo/assets/manifest.json', 'demo/assets/pages.json', 'demo/assets/quiz-manifest.json', 'demo/assets/quizzes/en.json', 'demo/assets/quizzes/nb.json', 'demo/assets/source.pdf', 'demo/assets/summaries/en-brief.json', 'demo/assets/summaries/en-detailed.json', 'demo/assets/summaries/nb-brief.json', 'demo/assets/summaries/nb-detailed.json', 'demo/review/flashcard-quality.md', 'demo/review/permissions.md', 'demo/review/quality.md', 'demo/review/quiz-quality.md', 'deployment/container-baseline.json', 'deployment/context-files.json', 'evaluation/epic-4/full-evaluation-results.json', 'evaluation/epic-4/full-evaluation.md', 'evaluation/epic-4/protocol.md', 'evaluation/epic-4/readiness.md', 'frontend/.npmrc', 'frontend/dist/assets/index-Cw0dBJeI.js', 'frontend/dist/assets/index-DFzIeBAV.css', 'frontend/dist/index.html', 'frontend/index.html', 'frontend/package-lock.json', 'frontend/package.json', 'frontend/src/App.css', 'frontend/src/App.tsx', 'frontend/src/api/client.ts', 'frontend/src/api/schema.json', 'frontend/src/api/types.ts', 'frontend/src/api/validate.ts', 'frontend/src/assets/brand.svg', 'frontend/src/components/Flashcards.tsx', 'frontend/src/components/Home.tsx', 'frontend/src/components/NewSessionDialog.tsx', 'frontend/src/components/Quiz.tsx', 'frontend/src/components/SourcePanel.tsx', 'frontend/src/components/StudyStatus.tsx', 'frontend/src/components/Summary.tsx', 'frontend/src/index.css', 'frontend/src/main.tsx', 'frontend/src/study/demoDocument.ts', 'frontend/src/study/useStudySession.ts', 'frontend/tsconfig.app.json', 'frontend/tsconfig.json', 'frontend/tsconfig.node.json', 'frontend/vite.config.ts', 'pyproject.toml', 'scripts/docker_demo.py', 'scripts/smoke_bootstrap.py', 'uv.lock'))
PUBLIC_FILES = PUBLIC_FILES | frozenset({'backend/tests/test_delivery_records.py', '.logs/camilla-halvorsen/952-2026-12-12-17-35-00-epic-4-manuell-gjennomgang.md'})
APPROVED_SOURCE_HASHES = {'.dockerignore': '13ce0a8d76f6a96b63f061dda8c3dd6a4b373df7f778ad1cfcfa392d09447d0e', 'Dockerfile': 'a0f8a099e13f6df44adda32f9d8d478837a0881170946bb1be793bb51fb6a233', 'backend/app/__init__.py': '4a8dc3131945eec9b02d4e465235c8209e5c29f3a67f0d243cbfde33f68f707c', 'backend/app/container_entry.py': 'cd5d3a840dc4908579e4d680d4f39136bf63149315efb635cdfd482612c52c42', 'backend/app/contracts.py': '932d745cb69270dae526b55ae99d357cb25583af658145b6c4731065edaa87c5', 'backend/app/demo_assets.py': '17084e94d42cf19e7a987730aa1f26104f2cf2659901abfc4b9c3cfe89075c70', 'backend/app/flashcard_assets.py': '6d2054d3927cf33a5c4e8faa0ca9bdab1cb0366d09bcc0d508d90b6fe6e2b198', 'backend/app/flashcard_validation.py': '00a08a702906e9edc00cacd8f11911a91b96d7341fb5b0546ab72207134fc9d3', 'backend/app/main.py': '4fa2ddfa48ed7114f0d6e7787eed5bf333e470187c5d6cada5621be4357e5379', 'backend/app/pdf_ipc.py': 'd480d9c4010a718d2605ab051d1b444bd96653479bca13dcfa26280f73eb34c4', 'backend/app/pdf_jobs.py': 'e14dc4b812879f9b2d47ace1db9bd9d655d5d75a62877cec61ec3623c1426ed7', 'backend/app/pdf_scratch.py': 'fa5de0855f7b15ecfc58566aa86e44ffbbe5dd597d39e1ebccaf52ca6f53a238', 'backend/app/pdf_worker.py': 'e6db714c0074d92be98109ccea1356f41cd12aa1169c013dc5d2fda385fa5fd9', 'backend/app/preparation.py': 'f7b63137538958ecc7cf57bf85f5fbff90eba3d5d0d463655c99ff4f62efc1c1', 'backend/app/quiz_assets.py': 'a049a3ddfb761927c011c95cae8e950cf99e15f28c520c10409beecc6a5421af', 'backend/app/quiz_validation.py': 'd9b4663c39b33f161216b991034b784f78dc10c791bafec96880ae96d3949b57', 'backend/app/sessions.py': '7ce1d1fa90cb1c86331c5e6c1e161f72e2751bd17e9cd0f2903dbbdbdf4f24a3', 'backend/app/summary_validation.py': 'e9e84e69b3d98e03c93fd666ecce1bfcef99960e5b855dbe491a860b5a51339e', 'demo/assets/flashcard-manifest.json': 'ccce91d0478570dcd214b512c8e71855fa21ec8c3d59225a54a35b8be9749a45', 'demo/assets/flashcards/en.json': 'a598cf2a81e44516ee4e87b6a8087b1cdf3a611a2f7369aa7147836799a50deb', 'demo/assets/flashcards/nb.json': '2fbbbda6d654bdf3ddc91a972923f4a6ae494e9168dd1e5f5b0fdd9f9ab90914', 'demo/assets/manifest.json': 'a18333910ab9dd054e0eeb92ae4b46fc50d025a2bc030c4401aaf641caed91c0', 'demo/assets/pages.json': '4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa', 'demo/assets/quiz-manifest.json': '2f720382a3416ecc49926d7d315c7a46f8427f77af463631929c4db1f195437b', 'demo/assets/quizzes/en.json': '98302f1ece31eb9348d0228aa92df54aafe2cc7cb2a9b3e6c2e1727c00062f1d', 'demo/assets/quizzes/nb.json': '7664c9fc0e8be13b87913447210471910f7b9c77f548092cc2b3e2068554defb', 'demo/assets/source.pdf': '5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084', 'demo/assets/summaries/en-brief.json': '8e05fc89ccba54a2cbe86060381a54f737e1e349fa738cc258771629ffa38d64', 'demo/assets/summaries/en-detailed.json': 'ff895725ddfaff925eb6f5aef318800e2e0cc0ef22af6ab158977d423ebd9048', 'demo/assets/summaries/nb-brief.json': 'b5a1dcd692e6e739f59f4eb5d765272147b1785d100ff95e6a49a49b4ebc2fd1', 'demo/assets/summaries/nb-detailed.json': '4fb12d3b9964ef922c68d576e0d2d8910f4ad13b386865bddcfcd477aacf614b', 'frontend/.npmrc': '3b88d1057add6f92ec23dc22dd017e312ded13a042deb0ba6f08bad85d936456', 'frontend/index.html': '0ee87d564091c7105fa515f334eec028c7d7331f3d3c37b66b9c8e7f6f540261', 'frontend/package-lock.json': '24d1d272acd144cf6a9f5d0addac665b8b0df59f0f524a3f13912a7201acd8d4', 'frontend/package.json': 'db8cff90adc42ce9c454e8fbef69043710ff0e7639348172183f772f0403c949', 'frontend/src/App.css': '68f01c20c2dfea099f0b9b62a795389ad133f63551319d596c21c6e8ded376ed', 'frontend/src/App.tsx': '6999f52a6c82890987c0f0a589ecfd103e2fae17fd9219809f3b43876addd1ad', 'frontend/src/api/client.ts': '80753ae59817527a5bee39f2ed3d36062595ba8a8157637717395eb93a079b03', 'frontend/src/api/schema.json': '057dfa58d6a3b2aec495cc9de8f720d70037a88f565b7625b107207fc3c7ac28', 'frontend/src/api/types.ts': '402e6e8401187ce77a818ee64a22652928b9f839ec1925873fd7b4653146db86', 'frontend/src/api/validate.ts': 'f35b59050dbed0464f928457739a2b761a89a927bc439f7906162f079bc31827', 'frontend/src/assets/brand.svg': '5ed0eb81a8841a54712f569556456f1631dd87ab30dfb30b0c925ade5d044342', 'frontend/src/components/Flashcards.tsx': '0138137547930da9e4c63b64efc4a73a329d003879621f1bdc78a89d5710597a', 'frontend/src/components/Home.tsx': '7a9a46901816c0601e550b73b33de2dfdc1e52a84873aa4d6d99bf418b0b093e', 'frontend/src/components/NewSessionDialog.tsx': '1a8cc887f642e1fc52a40248cf52c7d6e9cbe574fe78c140508435aab6f6410c', 'frontend/src/components/Quiz.tsx': '37bfb65d9285543a89e120ea6746f9bae94e69ac86b156e20a2497b54163a1b1', 'frontend/src/components/SourcePanel.tsx': '6a308163d365772e90a34733b2943332b64b50a5b5fef0f58b973a67e1c04460', 'frontend/src/components/StudyStatus.tsx': '076f7b54e4eacd93999adf5db197ac2245a50988cd07327c0d5669980a352d2f', 'frontend/src/components/Summary.tsx': '2cce802d39549bb04c34ce0a6804928018ab53dd4551536e097dbba34d7ae960', 'frontend/src/index.css': '1815cf03afcc1bf6b3e9fe08ce519e6addd233c0732d22e83ecc4a19acb06529', 'frontend/src/main.tsx': '6e9e5807fcbd48b75a96db5cbef36c996262196be42e6d4760dc86babbe61ad2', 'frontend/src/study/demoDocument.ts': 'afe3bb5872d702c340fdef39e5cb21eca7c74df0186f8e00bd93731223bb3633', 'frontend/src/study/useStudySession.ts': '9ce8c141dd5c0c6bb33181680e0ca3274cffc38d50e4b0b6db9f8d0baee0c29e', 'frontend/tsconfig.app.json': '8e5d12ba330e7d86409edec74b95451e0db22ee09b9426c94b5bf817571eddb0', 'frontend/tsconfig.json': '770b4140bbb581e2dfd9ea9946ffc9c75a1d86ba7d2db5f77c83e37cbdf9d808', 'frontend/tsconfig.node.json': 'd366cc0827139db39c61815f22491bbfda56c654354a42ad7795143d314e45e8', 'frontend/vite.config.ts': '7c63cb988dab717a2adb65de1b8efcb85b459690cf95692e19de923aa5831ad0', 'pyproject.toml': '01395af3157161d61d2ec7baf130e137316461e7cace86d14a30424a7a8d0d7f', 'uv.lock': 'db3cc4a1b76adeba760cb84ce72f528775db5bcd753b6f929734d55d7e4973fd', 'backend/app/source_policy.py': 'fdec6e677331b6198a0ef9f5bb19aeaa827c650ba091d293427a6c204231856c', 'backend/app/budget.py': '9e850de4fc6c1c1a83979df5c66e81cedf2610229779b0a8e8cb65e170d59b12', 'backend/app/preflight.py': '2768f5051d62622fa9eb37543dee58dd15b99485a2b7a5ef4e9242a4d71ff167', 'backend/app/generation.py': 'a6f99f66bbf6e6a8034e0de6e701090492e06f0d20ddb5ed45b09373bcff852d', 'backend/app/provider_config.py': '52fc6062580a2e4cea24b65039b52f1d76dedc268b209cbf7526ec7bd1913b73'}
APPROVED_CONFIGURATION_HASHES = {'deployment/context-files.json': 'f3b3b80ade429fa16273ec020ed0d580536e8554b19937ef07a54c7938ac3f72', 'deployment/container-baseline.json': '83022d335561492ede36cb58706de0b0578a37ce6c864c978a575f324f957077', 'compose.yaml': '81e4b2b384fa8cbbc28994d2b832dd5aa31cec184a83aed05e3f014e0bbbb5a0', 'scripts/docker_demo.py': 'afa35bef69478bba4777ca0f0baa1d1ec143ccbf4319ef5bb9d9258f81d25742', '.node-version': '8f8e373d500f414f7435fdc1d2fe9dd697e60cfb03b69657cecb873ac31b84df', '.python-version': '922fe0c3de073b01988e23348ea184456161678c5e329e6f34be89be24383f93', 'scripts/smoke_bootstrap.py': '47cb2d5152ef4628c0f260c700c69f3d6f7060d8aa7a21e580aeb95e3f878823'}
OBSERVED_BUILT_HASHES = {'frontend/dist/assets/index-Cw0dBJeI.js': '0d67621f6d9eb16ba82b180e647fbfe3be877c883c502fc2fcde2a6061de57ab', 'frontend/dist/assets/index-DFzIeBAV.css': '589dee0e4479924817224f14128316f2be63ba24b47f13eb6d9b7b21ff3a10a3', 'frontend/dist/index.html': '0d7327063dc10c375538939e4b101a8439f0ce87e3fdb078b10efc848b50c070'}


def public_path(root, name):
    if not isinstance(name, str) or not name or "\\" in name or ":" in name:
        raise ValueError('Noncanonical public path')
    path = PurePosixPath(name)
    if path.is_absolute() or str(path) != name or any(p in {'.', '..'} for p in path.parts) or name not in PUBLIC_FILES:
        raise ValueError('Unapproved public path')
    candidate = root / name
    if any(p.is_symlink() for p in (candidate, *candidate.parents)):
        raise ValueError('Symlink public input')
    return candidate


def load_json(root, name):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('Duplicate metadata key')
            result[key] = value
        return result
    return json.loads(public_path(root, name).read_text(), object_pairs_hook=unique)


def inventory(text):
    return dict((m[1], m[2].lstrip(': ')) for line in text.splitlines()
                if (m := re.match(r'^(?:- )?((?:FR-|NFR-|AR-|SR-|EV-|UX-DR)\d+)(.*)$', line)))


def validate_records(records, source):
    canonical = inventory(source)
    ids = [row['id'] for row in records]
    if len(ids) != len(set(ids)) or set(ids) != set(canonical):
        raise ValueError('Missing, duplicate, unexpected or retired requirement')
    for family, count in EXPECTED.items():
        if sum(x.split('-')[0] == family for x in ids) != count:
            raise ValueError('Incorrect family inventory')
    owners = dict((m[1], m[2].strip()) for line in source.splitlines()
                  if (m := re.match(r'\| ((?:FR-|NFR-|AR-|SR-|EV-|UX-DR)\d+) \| ([^|]+) \|', line)))
    for row in records:
        if row['wording'] != canonical[row['id']] or row['owners'] != owners[row['id']]:
            raise ValueError('Changed canonical wording or owner')
        if row['status'] not in {'blocked', 'unverified', 'failed', 'partial'}:
            raise ValueError('Unsupported readiness claim')
        if not all(row.get(field) for field in ('evidence_type', 'evidence', 'limitation', 'action', 'index_snapshot')):
            raise ValueError('Missing evidence scope or owner/action')
        if row['index_snapshot'] != 'local handoff index, 2026-12-12; not an execution revision' or 'evidence_revision' in row:
            raise ValueError('Misleading evidence revision')
        if any(not p.startswith('../') or p[3:] not in EVIDENCE_FILES for p in row['evidence']):
            raise ValueError('Unapproved requirement evidence')


def canonical_blocks(source):
    return source.split('### Story 4.10:')[1].split('### Epic 4 planning')[0].split('**Acceptance Criteria:**')[1].split('**Traceability:**')[0].strip()


def validate_entry(entry, source):
    declarations = re.findall(r'(?i)\breadiness\s*:\s*([^\s*]+)', entry)
    if declarations != ['blocked-by-missing-evidence.'] and declarations != ['blocked-by-missing-evidence']:
        raise ValueError('Require one blocked readiness declaration')
    blocks = [p.strip() for p in re.split(r'(?=\*\*Given\*\*)', canonical_blocks(source)) if p.strip()]
    sections = re.split(r'^### Block ', entry, flags=re.M)
    if len(blocks) != 7 or len(sections) != 8:
        raise ValueError('Require exactly seven numbered blocks')
    for number, (section, canonical, status) in enumerate(zip(sections[1:], blocks, BLOCK_STATUSES), 1):
        expected = rf'{number} — {status}\n\nOwner/action: ([^\n]+)\n\n'
        match = re.match(expected, section)
        if not match or not match[1].strip() or section[match.end():].strip() != canonical:
            raise ValueError('Wrong canonical block, number, status or owner/action')


def validate_rendered(rendered, records):
    headings = re.findall(r'^## (.+)$', rendered, re.M)
    if headings != [row['id'] for row in records]:
        raise ValueError('Rendered inventory has extra, duplicate, retired or missing IDs')
    for row in records:
        expected = f'## {row["id"]}\n\n{row["wording"]}\n\nOwners: {row["owners"]}. Status: **{row["status"]}**.'
        section = rendered.split(f'## {row["id"]}\n', 1)[1].split('\n## ', 1)[0]
        if expected not in rendered or any(row[field] not in section for field in ('evidence_type', 'index_snapshot', 'limitation', 'action')) or any(f']({link})' not in section for link in row['evidence']):
            raise ValueError('Rendered evidence differs from records')


def validate_identity(identity):
    if set(identity) != {'source_base_revision', 'local_source_tree', 'local_workflow_checkpoint', 'spec_baseline_commit', 'planning_revision', 'demo_sha256', 'readiness', 'source_files', 'configuration', 'built_files', 'built_observation', 'evidence_records'}:
        raise ValueError('Unexpected identity fields')
    if identity['built_observation'] != '2026-12-13 current local built bytes; portable source identity is per-file SHA-256; local_source_tree is diagnostic only':
        raise ValueError('Incorrect built observation scope')
    exact = {'source_base_revision': SOURCE_REVISION, 'local_source_tree': LOCAL_SOURCE_TREE, 'local_workflow_checkpoint': WORKFLOW_CHECKPOINT, 'spec_baseline_commit': WORKFLOW_CHECKPOINT, 'planning_revision': 'bb5098681fc5f4674db4c1f9f8c471b9d9690b3f', 'demo_sha256': DEMO_SHA256, 'readiness': 'blocked-by-missing-evidence'}
    if any(identity.get(k) != v for k,v in exact.items()):
        raise ValueError('Incorrect advertised identity')
    for field, approved in [('source_files', APPROVED_SOURCE_HASHES), ('configuration', APPROVED_CONFIGURATION_HASHES), ('built_files', OBSERVED_BUILT_HASHES)]:
        if identity.get(field) != approved:
            raise ValueError('Incorrect identity inventory or digest: ' + field)
    if set(identity['source_files']) & set(identity['configuration']):
        raise ValueError('Overlapping source/configuration inputs')
    if set(identity.get('evidence_records', {})) != EVIDENCE_FILES:
        raise ValueError('Incorrect evidence inventory')
    for record in identity['evidence_records'].values():
        if not re.fullmatch('[0-9a-f]{64}', record.get('sha256','')) or record.get('execution_revision') is not None or not record.get('execution_identity_note'):
            raise ValueError('Invalid evidence identity or invented execution revision')


def verified_inputs(root=ROOT):
    identity = load_json(root, 'delivery/identity.json')
    validate_identity(identity)  # All metadata names checked before they authorize reads.
    manifest = load_json(root, 'deployment/context-files.json')['files']
    if manifest != APPROVED_SOURCE_HASHES:
        raise ValueError('Incorrect package manifest')
    data = {}
    for mapping in (identity['source_files'], identity['configuration'], identity['built_files']):
        for name, digest in mapping.items():
            raw = public_path(root, name).read_bytes()
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError('Changed public input: ' + name)
            data[name] = raw
    index = data['frontend/dist/index.html'].decode()
    assets = re.findall(r'(?:src|href)="(/assets/[^\"]+)"', index)
    if {'frontend/dist' + asset for asset in assets} != BUILT_FILES - {'frontend/dist/index.html'}:
        raise ValueError('Unexpected built asset references')
    return identity, data


def markdown_anchors(text):
    seen = {}
    anchors = set()
    fenced = False
    for line in text.splitlines():
        if line.startswith('```'):
            fenced = not fenced
        match = re.match(r'^#{1,6}\s+(.+?)(?:\s+#+)?$', line)
        if not fenced and match:
            heading = re.sub(r'[`*_~]', '', match[1]).lower()
            slug = ''.join(c for c in heading if c in '-_ ' or unicodedata.category(c)[0] in {'L','N'}).replace(' ', '-')
            count = seen.get(slug, 0)
            seen[slug] = count + 1
            anchors.add(slug + (f'-{count}' if count else ''))
    return anchors


def validate_link(root, document, target):
    if '\\' in target or ':' in target or target.count('#') > 1:
        raise ValueError('Noncanonical evidence link')
    name, separator, fragment = target.partition('#')
    parts = list(PurePosixPath(document).parent.parts)
    if name:
        if name.startswith('/') or '//' in name:
            raise ValueError('Unsafe evidence link')
        for part in name.split('/'):
            if part == '..':
                if not parts:
                    raise ValueError('Link escapes repository')
                parts.pop()
            elif part in {'', '.'}:
                raise ValueError('Noncanonical evidence link')
            else:
                parts.append(part)
        resolved = '/'.join(parts)
    else:
        resolved = document
    path = public_path(root, resolved)
    if not path.is_file():
        raise ValueError('Broken public evidence link')
    if separator and (path.suffix != '.md' or not fragment or fragment not in markdown_anchors(path.read_text())):
        raise ValueError('Broken Markdown fragment')


def validate_evidence_bindings(records, identity):
    for row in records:
        expected = {p: identity['evidence_records'][p[3:]] for p in row['evidence']}
        if row.get('evidence_bindings') != expected:
            raise ValueError('Requirement evidence identity differs')


def check(root=ROOT):
    identity, data = verified_inputs(root)
    for name, record in identity['evidence_records'].items():
        if hashlib.sha256(public_path(root, name).read_bytes()).hexdigest() != record['sha256']:
            raise ValueError('Changed public evidence record')
    source = public_path(root, CANONICAL).read_text()
    records = load_json(root, 'delivery/requirements.json')
    validate_records(records, source)
    validate_evidence_bindings(records, identity)
    validate_rendered(public_path(root, 'delivery/requirements.md').read_text(), records)
    validate_entry(public_path(root, 'delivery/README.md').read_text(), source)
    links = 0
    for document in DOCUMENTS:
        for target in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)', public_path(root, document).read_text()):
            validate_link(root, document, target)
            links += 1
    print(f'PASS: 116 requirements, seven bound blocks, 64 source inputs, three authenticated built files and {links} public links/anchors; readiness remains blocked.')


if __name__ == '__main__':
    check()
