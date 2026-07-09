/**
 * Secure Groq / OpenAI Usage — Hackathon Starter
 * ================================================
 * This example demonstrates the CORRECT way to use LLM API providers
 * without hardcoding API keys.
 *
 * Setup:
 *   1. Copy .env.example to .env
 *   2. Add your API key:  GROQ_API_KEY=your_key_here
 *   3. npm install groq-sdk dotenv
 *   4. node samples/secure_groq.js
 */

require("dotenv").config();
const Groq = require("groq-sdk");

// ✅ SECURE: API key loaded from environment variable
const groq = new Groq({ apiKey: process.env.GROQ_API_KEY });

async function generateResponse(prompt) {
  if (!process.env.GROQ_API_KEY) {
    throw new Error(
      "GROQ_API_KEY not set! Copy .env.example to .env and add your key."
    );
  }

  const completion = await groq.chat.completions.create({
    messages: [{ role: "user", content: prompt }],
    model: "llama-3.3-70b-versatile",
  });

  return completion.choices[0]?.message?.content;
}

// --- OpenAI variant (same pattern) ---
// const OpenAI = require("openai");
// const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

async function main() {
  try {
    const result = await generateResponse("What is the capital of France?");
    console.log(`Groq says: ${result}`);
  } catch (error) {
    console.error(`⚠️  ${error.message}`);
  }
}

main();
