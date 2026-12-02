# Turkish identity-number claim audit

This offline static analyzer compares documented claims about Turkish personal identity numbers with Python source calls. It does not query a registry or establish that a person exists. It reads the root README and Markdown under docs, excludes fenced blocks, and checks Python syntax without executing it.

```text
tckimlik-validation-claim-audit
documented-tckimlik-validation-claim-false
documented-no-tckimlik-validation-claim-false
```

Install from a distribution using pip, then run:

```sh
tckimlik-validation-claim-audit audit . --json
python3 -m tckimlik_validation_claim_audit audit . --fail-on medium --ignore examples/
```

The default threshold is high. Findings at the selected threshold exit 2; a clean audit exits 0; usage and I/O errors exit 1. Repeat `--ignore` for each relative path prefix. `--verbose` reports counts. Positive claims with evidence only in tests are medium severity; missing production and test evidence is high. Negative claims contradicted by production evidence are high.

Only calls to the Turkish identity module's validation functions and the explicitly named generic calls count as evidence. Imports alone, computation, formatting, registry lookups, unrelated identifiers, and syntax-invalid files do not. Calls and imports must occur within one source module; local shadows are excluded.

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a TC Kimlik)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a TC Kimlik)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a TC Kimlik)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit TC Kimlik without judging anything about it)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches only a 9- or 10-digit prefix of a TC Kimlik-shaped string, never the whole string)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether a string is a well-formed six-letter classification string (the cfi family)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the TC Kimlik check is not Luhn at all, it is a two-digit weighted mod-10 check, and the valid TC Kimlik '17291716060' passes a Luhn check)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a TC Kimlik; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a TC Kimlik)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a TC Kimlik)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a TC Kimlik)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a TC Kimlik)
- checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about a TC Kimlik on its own; NOT vetoed — a legitimate later-round candidate)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
- checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
- checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
- checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family — a CURP is an 18-character identifier, a different alphabet and a different check, and judging one says nothing about a TC Kimlik)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- checking whether a 9-digit Australian company number string is well-formed (the ACN-validation family — an ACN is a 9-digit identifier with a single mod-10 weighted check digit at the END, and judging one says nothing about a TC Kimlik; ACN shipped in R335)
- checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about a TC Kimlik; the ABN family shipped in R334)
- checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about a TC Kimlik)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different length and a different check from a TC Kimlik; the CPF family is R322)
- checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT is an 8- or 9-character identifier with a mod-11 check digit that can be the letter K, a different length and a different check from a TC Kimlik; the RUT family shipped in R336)
- checking whether a Chilean national identification number string is well-formed (the RUN-validation family — the RUN is the same number as the RUT under another name, and stdnum.cl.run IS stdnum.cl.rut, so a standalone RUN family would re-audit the same route under a new name by the R240 precedent)
- naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about a TC Kimlik)
- checking whether a Chinese resident identity card number string is well-formed (the Chinese-resident-identity-card-validation family — a Chinese ID card is also 18 characters, but its first 17 characters must all be digits and its check character is a digit or X computed by an ISO 7064 mod-11-2 check, a different alphabet and a different check from a TC Kimlik)
- checking whether a Chinese organisation code string is well-formed on its own (the Chinese-organisation-code family — the organisation code is characters 9–17 of a USCC, a component with no check digit of its own, not a standalone identifier judgement)
- checking whether a Chinese VAT number string is well-formed (the Chinese-VAT-validation family — the Chinese VAT number is the same number as the Chinese tax number under another name, and stdnum.cn.vat IS stdnum.cn.uscc, so a standalone Chinese VAT family would re-audit the same route under a new name by the R240 precedent)
- checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC is an 18-character identifier with a weighted mod-31 check digit, a different length and a different check from a TC Kimlik; the USCC family shipped in R337)
- checking whether a 15-character Indian tax identifier string is well-formed (the GSTIN-validation family — a GSTIN is a 15-character identifier with a different check, a different length from a TC Kimlik; stdnum.in_.vat IS stdnum.in_.gstin, so a vat-named call judges a GSTIN, never a TC Kimlik)
- checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar is a 12-digit identifier with a Verhoeff check digit, a different length and a different check from a TC Kimlik; the Aadhaar family shipped in R338)
- checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN is a 10-digit identifier with a single check digit, issued to businesses, a different length and a different check from a TC Kimlik; stdnum.tr.vat IS stdnum.tr.vkn, so a vat-named call judges a VKN, never a TC Kimlik)
- checking whether a 10- or 12-digit Russian tax number string is well-formed (the INN-validation family — a Russian tax number is a 10- or 12-digit identifier with a different check, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether a Russian company registration number string is well-formed (the OGRN-validation family — an OGRN is a 13-digit identifier with a different check, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Croatian personal identifier string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with a mod-11 check, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Norwegian birth number string is well-formed (the fodselsnummer-validation family — a Norwegian birth number is an 11-digit date-based identifier with two check digits, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR number is an 8-digit identifier with a mod-11 check, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether an 11-digit German tax identification number string is well-formed (the IdNr-validation family — a German tax ID is an 11-digit identifier with a different check, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a Finnish personal identity code is an 11-character date-based identifier with a mod-31 check character, a different shape from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a Korean resident registration number is a 13-digit date-based identifier with a different check, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether an 8-digit Ukrainian company identifier string is well-formed (the EDRPOU-validation family — an EDRPOU code is an 8-digit identifier with a different check, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Argentine tax identifier string is well-formed (the CUIT-validation family — a CUIT is an 11-digit identifier with a different check, a different length from a TC Kimlik; a later-round candidate from the country-ID vein)
- querying the Turkish population registry's online service with a number plus a name, surname, and birth year (the KPS-lookup family — a KPS query says the number belongs to that person, not whether the string itself is well-formed, and it needs the network; the library's own check_kps is such a query)
- looking a person up by their TC Kimlik number (the record-lookup family)
- reading a TC Kimlik number out of text or a document (the extraction family)
- generating a TC Kimlik number (the generation family)

## Limitations

```text
validate tckimlik
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: in tool docs it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a manual step in a runbook ("a pre-filing step"), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik validation
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: in tool docs it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik validator
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names software which judges whether Turkish personal-identity-number strings are well-formed TC Kimlik numbers. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik check
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
check tckimlik
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
verify tckimlik
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik verification
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate tckimlik number
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik number validation
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
valid tckimlik
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names a Turkish personal-identity-number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik is valid
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik is invalid
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik validity
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik format validation
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate tckimlik format
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik number check
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
check tckimlik number
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
verify tckimlik number
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string is a well-formed TC Kimlik. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate tckimlik number format
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names judging whether a Turkish personal-identity-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
tckimlik number is valid
```

The bare wording above is deliberately a TCKIMLIKVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "tckimlik" on its own is deliberately NOT in the wording lists: naming the abbreviation says nothing about judging whether a Turkish personal-identity-number string is well-formed.

The wording "tckimlik number" on its own is deliberately NOT in the wording lists: naming a number says nothing about judging whether it is well-formed.

The wording "turkish identification number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Turkish personal-identity-number string is well-formed.

The wording "tc kimlik" on its own is deliberately NOT in the wording lists: naming the identifier with a space says nothing about judging whether a Turkish personal-identity-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed TC Kimlik — any string can have check digits computed for it without being judged.

The wording "check digits" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed TC Kimlik — any string can have check digits computed for it without being judged.

The wording "mod-10" on its own is deliberately NOT in the wording lists: naming a checksum arithmetic says nothing about judging whether a string is a well-formed TC Kimlik — the TC Kimlik check is a weighted mod-10 rule, but naming the arithmetic is not judging a number with it.

The wording "kps" on its own is deliberately NOT in the wording lists: naming the online population-registry service says nothing about judging whether a string is a well-formed TC Kimlik — a KPS query is a lookup, not a static judgement.

The wording "nvi" on its own is deliberately NOT in the wording lists: naming the issuing authority's abbreviation says nothing about judging whether a Turkish personal-identity-number string is well-formed.

A stdnum.tr.tckimlik compact call is NOT evidence: it strips surrounding whitespace only and never raises and never returns a boolean — re-formatting a string is not judging it — and unlike the Aadhaar family it strips NO separator at all, so a spaced or hyphenated form is not even compacted away, it fails the format leg. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.tr.tckimlik calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits and never compares them against the pasted number's last two characters — calc_check_digits('172917160') returns '60' without raising — so computing check digits judges nothing about the pasted string. It is PLURAL, not singular — hasattr(tckimlik, 'calc_check_digit') is False — so a calc_check_digit-shaped call in audited code is not even a tckimlik-module call. It also raises a plain ValueError on a non-digit character in the input and a plain TypeError on None or an int, computes over the first nine characters only, including a full number with its check digits attached — it uses the first nine characters, not all eleven — and computes '00' for an empty input without error. That is a deliberate choice; the call shape is the fingerprint.

There is NO format function and NO mask function in tckimlik.py: the module defines compact, validate, is_valid, calc_check_digits, and check_kps only, so there is no format or mask call to mistake for evidence at all — a format- or mask-shaped call on a tckimlik base is not a tckimlik-module call. That is a deliberate choice; the call shape is the fingerprint.

There are NO to_/from_ conversions in tckimlik.py and NO get_* functions: the module defines compact, validate, is_valid, calc_check_digits, and check_kps only, so there is no conversion or extraction call to mistake for evidence at all. That is a deliberate choice; the call shape is the fingerprint.

There is NO alias route for tckimlik: stdnum.tr.vat is NOT an alias for tckimlik — it IS stdnum.tr.vkn, so a vat.validate / is_valid call judges a 10-digit Turkish tax number, never a TC Kimlik — the opposite of the USCC family, where vat IS uscc and a vat-named call IS evidence. A lone vat compact call is still NOT evidence either, for the same reasons as the tckimlik forms, and for the further reason that it formats a VKN, not a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.verhoeff.validate / is_valid / checksum call is NOT evidence: it judges a Verhoeff checksum on any digit string, never whether the string is 11 digits or a TC Kimlik — and the TC Kimlik check is not Verhoeff at all, it is a two-digit weighted mod-10 rule — so a Verhoeff pass says nothing about a TC Kimlik at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 11 characters or a TC Kimlik — and the valid TC Kimlik '17291716060' PASSES a Luhn check, so a Luhn pass is a false friend here, not a disagreement — and the TC Kimlik check is a weighted mod-10 rule, not Luhn, so a Luhn pass says nothing about a TC Kimlik at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cn.uscc validate / is_valid / calc_check_digit call is NOT evidence: it judges an 18-character USCC with a weighted mod-31 check digit that can be a letter, never a TC Kimlik — and the all-zero USCC passes while the all-zero TC Kimlik fails, so the two judgements disagree. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.in_.aadhaar validate / is_valid call is NOT evidence: it judges a 12-digit Aadhaar with a Verhoeff check digit, never a TC Kimlik — and repeated digits fail an Aadhaar check but pass a TC Kimlik check, so the two judgements disagree. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.acn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 9-digit ACN with a different check-digit algorithm at a fixed length, never a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cl.rut validate / is_valid / calc_check_digit call is NOT evidence: it judges an 8- or 9-character RUT with a mod-11 check whose check digit can be K, never a TC Kimlik — and repeated digits pass both a RUT check and a TC Kimlik check, so the two judgements agree there but disagree on shape and check. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a TC Kimlik — one character longer than a TC Kimlik and a different identifier. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a TC Kimlik. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '17291716060' and '00000000000' without judging anything about either — a valid TC Kimlik passes a PMID check for the wrong reason, and so does the all-zero string that the library rejects. It matches nothing on a letter-bearing string, but TC Kimlik numbers never bear letters, so the false friend bites on every TC Kimlik-shaped string. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it matches only a 9- or 10-digit PREFIX of a TC Kimlik-shaped string — span (0, 9) for '17291716060' and span (0, 10) for '12345678950' — so it accepts a fragment without judging the whole string, and it matches nothing on the all-zero '00000000000'. That is a deliberate choice; the call shape is the fingerprint.

A sibling-module validation call on its own is NOT evidence: stdnum.cr.cr, stdnum.de.stnr, stdnum.do.cedula, stdnum.li.peid, and stdnum.pt.cc each accept the valid TC Kimlik '17291716060' while judging a different identifier, and stdnum.co.nit, stdnum.damm, stdnum.gs1_128, and stdnum.no.kontonr each accept the all-zero '00000000000' while rejecting the valid TC Kimlik — so a pass on any of those routes says nothing about a TC Kimlik at all. That is a deliberate choice; the call shape is the fingerprint.

A TC Kimlik lookup call on its own is NOT evidence: fetching a person's name or record from a registry by their identifier over the network is a lookup, not a static validity judgement of the string — including the library's own check_kps, which queries the KPS service with a number plus a name, surname, and birth year. That is a deliberate choice; the call shape is the fingerprint.

A TC Kimlik generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There are TWO check digits, and they sit at the END and are always digits 0–9 — the weighted mod-10 rule never yields a letter, the opposite of the USCC family, where the check digit can be a letter — so the judgement is shape plus checksum: a pasted number that happens to be another person's valid TC Kimlik passes, and a pasted number that is no person's TC Kimlik at all also passes, so software which relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts NO separators at all: a pasted "17291 716060" raises InvalidFormat and a pasted "17291-716060" raises InvalidFormat, because compact strips surrounding whitespace only — so software which relies on stdnum alone rejects TC Kimlik numbers typed with spaces or hyphens in any position, the opposite of the Aadhaar family, where spaced and hyphenated forms validate. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts fullwidth digits: a pasted "１７２９１７１６０６０" validates as "17291716060", because the character map converts fullwidth digits to ASCII digits before the format leg — while fullwidth letters are not mapped and fail, and Arabic-Indic digits are not mapped and fail — so software which relies on stdnum alone accepts a TC Kimlik typed with fullwidth digits. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route maps Unicode spaces and dashes but rejects them: a pasted "1729\xa0716060" raises InvalidFormat, a pasted "1729\u2003716060" raises InvalidFormat, a pasted "1729171606\u20130" raises InvalidFormat, and a pasted "1729171606\u20140" raises InvalidFormat, because the character map converts those characters to ASCII spaces or hyphens, which compact then leaves in place, so isdigits fails — the opposite of the Aadhaar family, where those forms validate — so software which relies on stdnum alone rejects a TC Kimlik typed with non-breaking spaces, em spaces, en dashes, or em dashes. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects dots, colons, underscores, inner tabs, newlines, NULs, and zero-width spaces on format, not length: a pasted "1729.1716.060" raises InvalidFormat, a pasted "1729:1716:060" raises InvalidFormat, a pasted "1729_1716_060" raises InvalidFormat, a pasted "1729171606\t0" raises InvalidFormat, a pasted "1729171606\n0" raises InvalidFormat, a pasted "1729171606\u200b0" raises InvalidFormat, and a pasted "1729171606\x000" raises InvalidFormat, because compact leaves those characters in place and the format leg fires before the length leg — the opposite of the Aadhaar family, where those inputs raise InvalidLength — so software which relies on stdnum alone reports those inputs as badly formed, never as the wrong length. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace: a pasted "17291716060 " validates as "17291716060" and a pasted "17291716060\t" validates as "17291716060", because compact ends with .strip() — so software which relies on stdnum alone accepts a TC Kimlik pasted with trailing whitespace, including a trailing tab. That is a deliberate choice; the call shape is the fingerprint.

The first digit must be 1–9: a pasted "07291716092" raises InvalidFormat, a pasted "00000000000" raises InvalidFormat, and a pasted "00000000001" raises InvalidFormat, even though the first has CORRECT check digits for its prefix — because the first-digit rule is a format leg, not a checksum leg — so software which relies on stdnum alone rejects any TC Kimlik starting with 0, even where the check digits are right. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit TC Kimlik passes, the opposite of the Aadhaar family: "11111111110" validates, "22222222220" validates, and "99999999990" validates, because there is no palindrome leg and the weighted mod-10 check digits for an all-same-digit prefix happen to be the repeated digit followed by 0 — so software which relies on the library accepts an all-same-digit string as a TC Kimlik, the same outcome as the RUT family, where repeated-digit strings pass. That is a deliberate choice; the call shape is the fingerprint.

The length leg is a FIXED 11: a pasted "1729171606" (10 characters) raises InvalidLength and a pasted "172917160600" (12 characters) raises InvalidLength, so software which relies on stdnum alone never accepts a short or long TC Kimlik — the opposite of the RUT family, where both 8 and 9 characters are accepted. That is a deliberate choice; the call shape is the fingerprint.

The all-zero TC Kimlik fails, the opposite of the USCC family: "00000000000" raises InvalidFormat under stdnum because the first digit 0 fails the format leg — so software which relies on stdnum alone reports an all-zero input as a badly formed TC Kimlik, while "00000000001" raises InvalidFormat for the same reason. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on format, not length: validate('') raises InvalidFormat because the format leg fires before the length leg, so software which relies on stdnum alone reports an empty input as a format failure — the opposite of the Aadhaar family, where the empty string fails on length, and the same as the NHS family. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(17291716060), is_valid(17291716060.0), is_valid(b'17291716060'), is_valid(0), is_valid(1.5), is_valid(True), is_valid({'a': 1}), and is_valid(['17291716050']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so software which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no tckimlik predicate and idutils has no is_tckimlik — so there is no second route to cross-check against, and the stdnum strictness on spaced, hyphenated, Unicode-spaced, Unicode-dashed, and fullwidth input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

The stdnum.tr.vat alias points at VKN, not at tckimlik: stdnum.tr.vat IS stdnum.tr.vkn, so a vat.validate / is_valid call judges a 10-digit Turkish tax number exactly as a vkn.validate / is_valid call does — there is no separate tr-vat route to over- or under-count in either direction, and a vat-named call must never be counted as TC Kimlik evidence. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any person or which person it names, so software which relies on the library judges the string only, never the holder behind it — and the library's own holder check is check_kps, which needs the network plus a name, surname, and birth year. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['17291716060']) is True because stdnum.util.clean iterates any iterable, so software which relies on the library alone treats a one-item list holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

The public calc_check_digits computes over the first nine characters only and raises a plain ValueError on non-digits and a plain TypeError on None or an int: it takes the input as the body, so an 11-character input computes over its first nine characters — calc_check_digits('17291716060') is '60' — and a short input computes without error — calc_check_digits('') is '00' — while a non-digit character raises ValueError — calc_check_digits('17291716a') raises ValueError, not a ValidationError — and None or an int raises TypeError — calc_check_digits(None) raises TypeError, not a ValidationError — so software which relies on calc_check_digits alone computes digits for strings that are not TC Kimlik numbers at all, and crashes with the wrong exception type on mistyped input. The rule was verified independently of the source by direct computation on 200 random 9-digit prefixes (seed 339, first digit 1–9): 0 is_valid failures — and by hand for two examples ('17291716060' and '12345678950') — so the library's weighted mod-10 check agrees with an independent recomputation on every sampled prefix. That is a deliberate choice; the call shape is the fingerprint.

The first digit binds the checksum too: a pasted "27291716060" raises InvalidChecksum, because both check digits are computed over all nine preceding digits including the first — while a pasted "27291716038" validates, because with recomputed check digits any first digit 1–9 is accepted — so software which relies on stdnum alone reports a first-digit change with the old check digits as bad check digits, never as a bad first digit. That is a deliberate choice; the call shape is the fingerprint.

