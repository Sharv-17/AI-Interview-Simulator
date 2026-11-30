// Site-wide settings for Anvora. Every value here is shown on the site
// (footer, privacy policy, terms), so keep them accurate.

export const site = {
  name: 'Anvora',
  // Your custom domain, without https://.
  domain: 'anvora.in',
  // The person or company that runs the site (shown in the privacy policy and terms).
  operatorName: 'Anvora',
  contactEmail: 'hello@anvora.in',
  // Date the current privacy policy and terms take effect.
  policyEffectiveDate: '30 November 2026',
  // Courts and law that govern the terms.
  governingLaw:
    'the laws of India, and the courts at Mumbai, Maharashtra have exclusive jurisdiction over any dispute',
  // Company that runs the AI model which scores answers, as set in backend/.env (LLM_PROVIDER).
  aiProviderName: 'Groq',
  // Where the database is hosted, for example "Neon (PostgreSQL)".
  databaseHostName: 'Neon (PostgreSQL)',
  // How long you keep interview data. There is no deletion job yet, so this must not promise
  // automatic expiry: data is kept until the person asks for it to be deleted.
  retentionPeriod: 'until you ask us to delete it (we do not delete it automatically)',
}

// Must match MAX_RECORDING_SECONDS in backend/.env (default 60).
export const MAX_RECORDING_SECONDS = 60

// Must match MAX_ANSWER_CHARS in backend/.env (default 20000).
export const MAX_ANSWER_CHARS = 20000
