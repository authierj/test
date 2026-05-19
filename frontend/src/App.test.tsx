import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

const chatKitMock = vi.hoisted(() => ({
  useChatKit: vi.fn(),
}));

vi.mock("@openai/chatkit-react", () => ({
  ChatKit: ({ className, control }: { className?: string; control: unknown }) => (
    <div className={className} data-control={String(Boolean(control))} data-testid="chatkit" />
  ),
  useChatKit: chatKitMock.useChatKit,
}));

import { App } from "./App";

describe("App", () => {
  beforeEach(() => {
    window.localStorage.clear();
    chatKitMock.useChatKit.mockReset();
    chatKitMock.useChatKit.mockReturnValue({ control: { mounted: true } });
  });

  it("renders the ChatKit component", () => {
    render(<App />);

    expect(screen.getByTestId("chatkit")).toBeTruthy();
    expect(screen.getByText("Zurich Tax Desk")).toBeTruthy();
  });

  it("uses the same-origin ChatKit endpoint by default", () => {
    render(<App />);

    expect(chatKitMock.useChatKit).toHaveBeenCalledWith(
      expect.objectContaining({
        api: expect.objectContaining({
          url: "/chatkit",
        }),
      }),
    );
  });

  it("configures the Zurich tax guidance prompts and placeholder", () => {
    render(<App />);

    expect(chatKitMock.useChatKit).toHaveBeenCalledWith(
      expect.objectContaining({
        composer: expect.objectContaining({
          placeholder:
            "Ask about Zurich tax returns, deductions, residency, or withholding tax…",
        }),
        startScreen: expect.objectContaining({
          greeting: "Zurich tax guidance for real-world filing prep",
          prompts: expect.arrayContaining([
            expect.objectContaining({ label: "First tax return" }),
            expect.objectContaining({ label: "Employee deductions" }),
          ]),
        }),
      }),
    );
  });
});
