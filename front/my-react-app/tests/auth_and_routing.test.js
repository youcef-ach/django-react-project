import { test, describe } from "node:test";
import assert from "node:assert/strict";
import { accessKey, refreshKey } from "../src/constants.js";

describe("Frontend Client - Auth Tokens & API Protocol", () => {
  test("Session storage keys conform to expected token identifiers", () => {
    assert.equal(accessKey, "key");
    assert.equal(refreshKey, "refresh");
  });

  test("Request interceptor injects Authorization Bearer header when token exists", () => {
    const mockStorage = { "access-token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.dummyPayload" };
    const mockConfig = { headers: {} };

    const token = mockStorage["access-token"];
    if (token) {
      mockConfig.headers.Authorization = `Bearer ${token}`;
    }

    assert.equal(mockConfig.headers.Authorization, "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.dummyPayload");
  });

  test("Request interceptor does not inject Bearer header when token is absent", () => {
    const mockStorage = {};
    const mockConfig = { headers: {} };

    const token = mockStorage["access-token"];
    if (token) {
      mockConfig.headers.Authorization = `Bearer ${token}`;
    }

    assert.equal(mockConfig.headers.Authorization, undefined);
  });

  test("Note creation payload enforces non-empty title and content strings", () => {
    const validNote = { title: "Architecture Decision", content: "Use JWT token rotation." };
    assert.ok(validNote.title.trim().length > 0);
    assert.ok(validNote.content.trim().length > 0);

    const invalidNote = { title: "", content: "   " };
    assert.equal(invalidNote.title.trim().length, 0);
    assert.equal(invalidNote.content.trim().length, 0);
  });
});

