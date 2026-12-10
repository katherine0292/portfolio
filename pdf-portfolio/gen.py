"""Builds index.html from index.src.html, inserting highlighted code excerpts.

Excerpts are copied from the CircleU and Wildling repositories (see SNIPPETS).
"""
import pathlib
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import SwiftLexer, JavascriptLexer

HERE = pathlib.Path(__file__).parent

SNIPPETS = {
    # CircleU · Circleu/Services/GuestJournal/GuestSuggestionEngine.swift (excerpt)
    "swift": (SwiftLexer(), '''enum GuestFallbackReason: Equatable, Sendable, CaseIterable {
    case deviceNotEligible, appleIntelligenceOff, modelNotReady
    case needsNewerSystem, unavailable, modelDidNotAnswer

    /// At most 60 characters (a supporting line in the screen content guidelines).
    var line: String {
        switch self {
        case .deviceNotEligible: "This iPhone can’t run Apple Intelligence."
        case .appleIntelligenceOff: "Apple Intelligence is off in Settings."
        case .modelNotReady: "Apple Intelligence is still getting ready."
        case .modelDidNotAnswer: "Apple Intelligence couldn’t answer this time."
        // …
        }
    }
}

func reflection(for words: String) async throws -> GuestReflectionSuggestion {
    let clean = words.trimmingCharacters(in: .whitespacesAndNewlines)
    guard !clean.isEmpty else { throw GuestSuggestionError.noWords }
    let unavailable = guidedOnly ? nil : modelUnavailableReason()
    if !guidedOnly, unavailable == nil, #available(iOS 26.0, *),
       let result = try? await AppleIntelligenceReflectionEngine(fallback: NoFallbackEngine())
           .analyze(transcript: clean, durationSeconds: 0) {
        return Self.suggestion(from: result, source: .onDevice)
    }
    var guided = Self.suggestion(from: try await LocalReflectionEngine()
        .analyze(transcript: clean, durationSeconds: 0), source: .guided)
    guided.fallbackReason = shownReason(unavailable)
    return guided
}'''),
    # Wildling · v2/core/config.js + v2/core/care.js (excerpts)
    "js": (JavascriptLexer(), '''// Reason codes. `owner` decides where feedback appears:
// system → cursor / tracking indicator; creature → the cat's body; result → both.
export const REASONS = Object.freeze({
  TRACKING_LOST: 'system',
  INTENT_UNCERTAIN: 'system',
  NEED_REST: 'creature',
  TOO_FULL: 'creature',
  PRESSURE_HIGH: 'creature',
  CONTACT_ACCEPTED: 'result',
  SPACE_RESPECTED: 'result',
  // …
});

export function updateContact(c, ctx, dt) {
  if (!c.contact.active) return;
  const h = ctx.hand;
  if (!h.valid) { endContact(c, ctx, 'tracking'); c.hint('TRACKING_LOST'); return; }
  if (c.needs.stress >= c.p.limits.stressRefuse) { endContact(c, ctx, 'stress'); return; }
  // …
}
// Only a contact that ended normally is evidence about rhythm.
const validity = cause === 'tracking' || cause === 'startle' || cause === 'stress'
  ? 'interrupted' : 'valid';'''),
}


FOOT = '  <div class="foot"><span>林尚澄　·　交互设计作品集 2026　·　{{PN}}</span><span><i></i><i></i><i></i></span></div>\n'


def decorate(section):
    """Give content pages a chapter number and running title for the decorative layer in style.css."""
    import re
    eb = re.search(r'class="eyebrow"><span class="dot"></span>([^<]+?) · (\d\d)</div>', section)
    tt = re.search(r'class="title">(.*?)</div>', section)
    if not eb or not tt:
        return section
    title = re.sub(r"<[^>]+>", "", tt.group(1)).strip()
    attrs = ' data-n="%s" data-run="%s　%s · %s"' % (eb.group(2), eb.group(1), eb.group(2), title)
    return section.replace("<section ", "<section" + attrs + " ", 1)


def number_pages(src):
    """Fill {{PN}} with each section's page number and {{P:key}} with a project's first page."""
    import re
    pieces = re.split(r"(?=<section )", src)
    starts, n = {}, 0
    for i, piece in enumerate(pieces):
        if piece.startswith("<section "):
            n += 1
            m = re.match(r'<section [^>]*data-p="([a-z]+)"', piece)
            if m:
                starts[m.group(1)] = n
            piece = decorate(piece)
            k = piece.rindex("</section>")
            piece = piece[:k] + FOOT + piece[k:]
            pieces[i] = piece.replace("{{PN}}", "%02d" % n)
    out = "".join(pieces)
    for key, page in starts.items():
        out = out.replace("{{P:%s}}" % key, "%02d" % page)
    return out


def render():
    src = (HERE / "index.src.html").read_text(encoding="utf-8")
    for key, (lexer, code) in SNIPPETS.items():
        fmt = HtmlFormatter(style="xcode" if key == "swift" else "default", noclasses=True, nowrap=True)
        src = src.replace("{{CODE:%s}}" % key, highlight(code, lexer, fmt))
    src = number_pages(src)
    (HERE / "index.html").write_text(src, encoding="utf-8")
    # Long-scroll web version: same excerpts, no page numbering.
    long = (HERE / "long.src.html").read_text(encoding="utf-8")
    for key, (lexer, code) in SNIPPETS.items():
        fmt = HtmlFormatter(style="xcode" if key == "swift" else "default", noclasses=True, nowrap=True)
        long = long.replace("{{CODE:%s}}" % key, highlight(code, lexer, fmt))
    (HERE / "long.html").write_text(long, encoding="utf-8")


if __name__ == "__main__":
    render()
