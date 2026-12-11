import schema from './schema.json'

// Validate the backend-generated wire schema at the untrusted JSON boundary.
// This deliberately supports only the keywords emitted by contracts.py today.
type Rule = { $ref?: string; type?: string; const?: unknown; enum?: unknown[];
  oneOf?: Rule[]; anyOf?: Rule[]; required?: string[]; properties?: Record<string, Rule>;
  additionalProperties?: boolean | Rule; propertyNames?: Rule; items?: Rule; minItems?: number; maxItems?: number;
  minLength?: number; maxLength?: number; pattern?: string; minimum?: number; maximum?: number }
const definitions = schema.$defs as Record<string, Rule>
function matches(value: unknown, rule: Rule): boolean {
  if (rule.$ref) return matches(value, definitions[rule.$ref.split('/').pop()!])
  if (rule.oneOf && rule.oneOf.filter(part => matches(value, part)).length !== 1) return false
  if (rule.anyOf && !rule.anyOf.some(part => matches(value, part))) return false
  if ('const' in rule && value !== rule.const) return false
  if (rule.enum && !rule.enum.includes(value)) return false
  if (rule.type === 'null') return value === null
  if (rule.type === 'boolean' && typeof value !== 'boolean') return false
  if (rule.type === 'string') {
    if (typeof value !== 'string') return false
    const length = [...value].length
    if (length < (rule.minLength ?? 0) || length > (rule.maxLength ?? Infinity) ||
      (rule.pattern && !new RegExp(rule.pattern).test(value))) return false
  }
  if (rule.type === 'integer' || rule.type === 'number') {
    if (typeof value !== 'number' || !Number.isFinite(value) ||
      (rule.type === 'integer' && !Number.isInteger(value)) ||
      value < (rule.minimum ?? -Infinity) || value > (rule.maximum ?? Infinity)) return false
  }
  if (rule.type === 'array') {
    if (!Array.isArray(value) || value.length < (rule.minItems ?? 0) ||
      value.length > (rule.maxItems ?? Infinity) ||
      (rule.items && !value.every(item => matches(item, rule.items!)))) return false
  }
  if (rule.type === 'object') {
    if (typeof value !== 'object' || value === null || Array.isArray(value)) return false
    const object = value as Record<string, unknown>
    if (rule.required?.some(key => !Object.hasOwn(object, key))) return false
    for (const key of Object.keys(object)) {
      if (rule.propertyNames && !matches(key, rule.propertyNames)) return false
      const property = rule.properties && Object.hasOwn(rule.properties, key) ? rule.properties[key] : undefined
      if (property ? !matches(object[key], property) : rule.additionalProperties === false) return false
      if (!property && typeof rule.additionalProperties === 'object' && !matches(object[key], rule.additionalProperties)) return false
    }
  }
  return true
}
export function validContract(value: unknown, name: string): boolean {
  return Object.hasOwn(definitions, name) && matches(value, definitions[name])
}
