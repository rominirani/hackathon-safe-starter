/**
 * Secure Firebase Configuration — Hackathon Starter
 * ===================================================
 * This example demonstrates the CORRECT way to initialize Firebase
 * without hardcoding your configuration values.
 *
 * For Vite projects: environment variables must be prefixed with VITE_
 * For Next.js projects: use NEXT_PUBLIC_ prefix instead
 *
 * Setup:
 *   1. Copy .env.example to .env
 *   2. Add your Firebase config values to .env
 *   3. Import this module in your app
 */

import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";
import { getFirestore } from "firebase/firestore";

// ✅ SECURE: All config values loaded from environment variables
// For Vite projects, use import.meta.env.VITE_*
const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY,
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN,
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID,
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET,
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID,
  appId: import.meta.env.VITE_FIREBASE_APP_ID,
};

// Validate that required config values are present
const requiredKeys = ["apiKey", "authDomain", "projectId"];
for (const key of requiredKeys) {
  if (!firebaseConfig[key]) {
    console.error(
      `⚠️  Missing Firebase config: ${key}. Check your .env file.`
    );
  }
}

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Export initialized services
export const auth = getAuth(app);
export const db = getFirestore(app);
export default app;
