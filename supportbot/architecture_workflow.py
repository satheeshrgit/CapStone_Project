"""Print the architecture workflow diagram and scenario guide for the support bot.

Run from the repository root with:
    python -m supportbot.architecture_workflow

For a visual browser version, open architecture-workflow.html in a browser.
This is documentation only; the application flow is implemented in graph.py
and service.py.
"""

from __future__ import annotations


ARCHITECTURE = r"""
CUSTOMER MESSAGE
      |
      v
UI / API
      |
      v
service.run_support_request()                 [service.py]
  - initializes SupportState
  - starts request trace
      |
      v
build_support_graph() -> classify node       [graph.py]
  1. Run safety.detect_sensitive()            [safety.py]
  2. If a sensitive rule matches, bypass AI and escalate
  3. Otherwise:
       AI available -> classify with AI
       AI disabled/fails/invalid -> keyword-rule fallback
      |
      +----------------------+----------------------+----------------------+
      |                      |                      |                      |
      v                      v                      v                      v
  account                loan / card             general               escalation
  tools.py               tools.py                knowledge.py          safety.py
  account_snapshot()     loan_estimate()         retrieve help docs    fixed guidance
                         card_snapshot()         |                     + case summary
                                                 +-- found -> answer
                                                 +-- none  -> no-guess reply
      |                      |                      |                      |
      +----------------------+----------------------+----------------------+
                                     |
                                     v
                              GRAPH RESULT
                                     |
                                     v
                       service.run_support_request()
                           |                  |
                    not escalated         escalated
                           |                  |
                    no ticket needed     mask PII in transcript
                                              |
                                              v
                                  tickets.TicketStore.open_ticket()
                                      |                    |
                                  saved OK              save fails
                                      |                    |
                              ticket ID in reply    log warning and show
                              pending manager       support phone number
                                      |
                                      v
                       MANAGER CONSOLE (tickets.py)
                         demo sign-in: name + passcode
                         queue sorted by decision deadline
                         review summary, masked chat, history
                                      |
                           +----------+----------+
                           |                     |
                         approve               reject
                           |                     |
                      approved                rejected
                           |              manager note shown
                    specialist starts         to customer
                           |
                      in progress
                           |
                       resolved
                           |
                           v
               CUSTOMER TRACKS TICKET IN "MY TICKETS"
               status and latest manager/specialist note
               refresh about every 30 seconds

Every graph route ends after producing a response. Each request also gets
a trace ID and request metrics. Sensitive ticket transcripts are masked
before saving; the customer-facing safety guidance is pre-approved. Only
escalated requests enter the manager workflow; ordinary requests end in chat.
"""


SCENARIOS = (
    (
        "1) Everyday account question",
        '"Show my balance" -> no safety match -> account intent -> '
        "account_snapshot() -> answer with account data -> no ticket.",
    ),
    (
        "2) Keyword-detected fraud or stolen card",
        '"I see a suspicious transaction" -> safety rules match fraud -> '
        "AI is bypassed -> fixed safety guidance -> PII-masked transcript -> "
        "ticket waits for manager approval.",
    ),
    (
        "3) General bank policy question",
        '"What is the international wire fee?" -> general route -> retrieve help '
        "passages -> answer with cited sources. If no passage is relevant, "
        "return the no-answer reply instead of guessing.",
    ),
    (
        "4) AI disabled, unavailable, or returns an unusable classification",
        "Use the keyword rules as the fallback and set model_warning when an "
        "AI classification attempt fails or cannot be parsed. The resulting "
        "intent still follows the normal route branches.",
    ),
    (
        "5) AI detects a sensitive request missed by keyword rules",
        "AI may select escalation and provide a category. If its category "
        "cannot be parsed, use the 'other' specialist category; then show "
        "fixed guidance and create a ticket.",
    ),
    (
        "6) Ticket storage fails",
        "The graph still returns the escalation response. Ticket creation logs "
        "a warning, leaves ticket_id empty, and appends the customer-service "
        "phone note rather than claiming a ticket was opened.",
    ),
    (
        "7) Personal information in an escalated conversation",
        "Before ticket storage, mask_pii() replaces email addresses, removes "
        "PINs/passwords/codes, and masks long number runs while preserving "
        "their last four digits. The original customer message is still used "
        "for routing and the immediate reply.",
    ),
    (
        "8) End-to-end: stolen card to resolution",
        "Customer reports a stolen card -> the bot gives immediate guidance "
        "and opens a masked ticket -> the manager reviews it and approves "
        "with a note -> a specialist starts work and later resolves it with "
        "an update -> the customer follows status and notes under My tickets.",
    ),
)


def main() -> None:
    """Write the architecture diagram and representative scenarios."""
    print(ARCHITECTURE.strip())
    print("\nSCENARIO WALKTHROUGHS")
    print("=====================")
    for title, description in SCENARIOS:
        print(f"\n{title}\n  {description}")


if __name__ == "__main__":
    main()
