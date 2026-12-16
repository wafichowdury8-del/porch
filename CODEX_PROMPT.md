Continue building "Porch", a hackathon project. The theme is parent, teacher and
student connection. Read README.md first. index.html is a working single-file demo.
Keep its look, wording and features. Don't redesign it.

GOAL: turn the demo into a real app that judges can use from two devices at once.

STEPS, in order. Stop after any step if time runs short, and keep the demo working.
1. Move to Next.js (App Router) + TypeScript. Port the CSS as-is. Keep the same screens:
   welcome, class list (teacher), circle.
2. Add a real backend. Supabase is fine (Postgres + auth), or SQLite with Next.js API
   routes if there's no internet setup time. Tables: users, circles, circle_members,
   messages (id, circle_id, author_id, kind, text, feel, created_at), message_recipients
   (for private messages), thanks, time_accepts.
3. Enforce privacy ON THE SERVER: a user only receives messages where they are the
   author, a recipient, or the message has no recipients. Add a test that proves
   the mom cannot read a message sent "Only Mr. Kim".
4. Live updates (Supabase realtime or polling every 3s) so a message sent on one
   phone appears on the other.
5. Demo login: one-click buttons for Maya, Nadia and Mr. Kim, plus seed data that
   matches index.html. Make all 4 student circles work.
6. Nice to have: teacher gets a gentle alert when a student checks in as "Stressed"
   or "I want to talk" (only if the student shared it with the teacher).

RULES
- Accessibility stays: large tap targets, visible focus, high contrast, bigger text,
  read aloud, works at 390px wide with no sideways scroll.
- No new features beyond the steps above. Reuse code; don't add layers you don't need.
- Check current docs for any library before using it.

DONE MEANS: it builds, you ran the demo on two browser windows as different people,
the privacy test passes, and the README lists the run steps and what's still mocked.
