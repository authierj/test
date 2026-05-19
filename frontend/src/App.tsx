import { ChatKit, useChatKit } from "@openai/chatkit-react";

const apiBaseUrl =
  (import.meta.env.VITE_API_BASE_URL as string | undefined)?.trim().replace(/\/$/, "") || "";
const chatkitApiUrl = apiBaseUrl ? `${apiBaseUrl}/chatkit` : "/chatkit";
const domainKey =
  (import.meta.env.VITE_CHATKIT_DOMAIN_KEY as string | undefined)?.trim() || "local-dev";
const threadStorageKey = "zurich-tax-thread-id";
const userStorageKey = "zurich-tax-user-id";

export function App() {
  const { control } = useChatKit({
    api: {
      url: chatkitApiUrl,
      domainKey,
      fetch: (input, init) => {
        const existingHeaders = new Headers(init?.headers);
        const storedUserId = getStarterUserId();
        existingHeaders.set("x-starter-user-id", storedUserId);
        return fetch(input, {
          ...init,
          headers: existingHeaders,
        });
      },
    },
    theme: {
      colorScheme: "light",
      radius: "round",
      density: "normal",
      typography: {
        baseSize: 15,
        fontFamily: "\"IBM Plex Sans\", \"Avenir Next\", \"Segoe UI\", sans-serif",
      },
    },
    composer: {
      placeholder: "Ask about Zurich tax returns, deductions, residency, or withholding tax…",
    },
    history: {
      enabled: true,
      showDelete: true,
      showRename: true,
    },
    threadItemActions: {
      feedback: true,
      retry: true,
    },
    startScreen: {
      greeting: "Zurich tax guidance for real-world filing prep",
      prompts: [
        {
          label: "First tax return",
          prompt:
            "I just moved to Zurich. What documents should I gather for my first personal tax return?",
          icon: "compass",
        },
        {
          label: "Employee deductions",
          prompt:
            "I am a salaried employee in Zurich. Which common deductions should I review before filing?",
          icon: "sparkle",
        },
        {
          label: "Withholding tax",
          prompt:
            "I pay withholding tax in Zurich. When should I still look into an ordinary tax return or professional advice?",
          icon: "sparkle",
        },
      ],
    },
    initialThread: window.localStorage.getItem(threadStorageKey) || undefined,
    onThreadChange: ({ threadId }) => {
      if (threadId) {
        window.localStorage.setItem(threadStorageKey, threadId);
      }
    },
  });

  return (
    <main className="app-shell">
      <section className="briefing-panel">
        <div className="briefing-copy">
          <p className="eyebrow">Zurich Personal Tax Guide</p>
          <h1>Zurich Tax Desk</h1>
          <p className="lede">
            A finance chat app for people living or working in Zurich who want clearer questions,
            better filing prep, and faster orientation before they talk to a professional.
          </p>
        </div>
        <div className="signal-strip" aria-label="assistant-guardrails">
          <span>Zurich-focused</span>
          <span>Educational only</span>
          <span>Verify rates and deadlines</span>
        </div>
        <div className="compliance-note">
          <p className="note-kicker">Use it for</p>
          <p>
            Return prep, deduction checklists, relocation questions, withholding-tax context, and
            organizing what to ask a Swiss tax adviser.
          </p>
        </div>
        <div className="topic-grid">
          <article>
            <h2>Best for</h2>
            <p>Employees, new arrivals, families, and side-income earners preparing a Zurich return.</p>
          </article>
          <article>
            <h2>Escalate when</h2>
            <p>Permit status, cross-border income, or large tax positions could materially change what you owe.</p>
          </article>
          <article>
            <h2>Approach</h2>
            <p>The assistant asks for facts first, then gives practical next steps instead of pretending certainty.</p>
          </article>
        </div>
        <div className="disclaimer-card">
          <p className="note-kicker">Important</p>
          <p>
            This app is not a fiduciary or legal service. Confirm filing decisions with the Zurich
            tax office, your commune, or a qualified Swiss tax professional.
          </p>
        </div>
      </section>
      <section className="chat-panel">
        <div className="chat-panel-header">
          <p className="chat-label">Live chat</p>
          <p className="chat-caption">
            Bring your salary, permit, family, and move-date details for better answers.
          </p>
        </div>
        <div className="chat-frame">
          <ChatKit control={control} className="chatkit-root" />
        </div>
      </section>
    </main>
  );
}

function getStarterUserId(): string {
  const existing = window.localStorage.getItem(userStorageKey);
  if (existing) {
    return existing;
  }
  const generated = `zurich-tax-user-${crypto.randomUUID()}`;
  window.localStorage.setItem(userStorageKey, generated);
  return generated;
}
