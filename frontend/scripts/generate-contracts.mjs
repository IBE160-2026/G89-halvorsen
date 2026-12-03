// Local schema only: the generator never resolves URLs or fetches remote references.
import { readFile, writeFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { compile } from 'json-schema-to-typescript'
const schemaUrl = new URL('../src/api/schema.json', import.meta.url)
const schema = JSON.parse(await readFile(schemaUrl, 'utf8'))
function checkRefs(value) {
  if (value && typeof value === 'object') {
    if ('$ref' in value && !value.$ref.startsWith('#/')) throw new Error('Only local references are permitted')
    for (const child of Object.values(value)) checkRefs(child)
  }
}
checkRefs(schema)
export const generatedTypes = await compile(schema, 'Contracts', {
  bannerComment: '// Generated from backend/app/contracts.py via schema.json. Do not edit.',
  cwd: fileURLToPath(new URL('../src/api/', import.meta.url)),
  $refOptions: { resolve: { http: false, file: false } },
  additionalProperties: false,
  style: { singleQuote: true, semi: false, tabWidth: 2 },
})
if (process.argv.includes('--stdout')) process.stdout.write(generatedTypes)
else await writeFile(new URL('../src/api/types.ts', import.meta.url), generatedTypes)
