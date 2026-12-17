<div dir="rtl">

# תוכנית עבודה: שילוב מודלים (Claude כמתזמר + GPT-6.3 Astra כעובד)

מבוסס על הסרטון: https://youtu.be/NeomX-q4XuE
(הסרטון נותח בניתוח AI אוטומטי, כך שמספרים ושמות פקודות צריך לאמת בשלב 1.)

## הרעיון בקצרה

לא עוברים בין מערכות כל פעם שיוצא מודל חדש. Claude Code נשאר המרכז, והוא מחלק את העבודה:

| תפקיד | מודל | מה עושה |
|---|---|---|
| מתזמר | Claude Fable 5.2 (או Opus 5.5) בתוך Claude Code | מפרק את המטרה למשימות, כותב מפרט לכל עובד, בודק, ממזג |
| עובדים | GPT-6.3 Astra דרך Codex CLI | מממשים במקביל, כל אחד ב-worktree נפרד |
| בקרה | המתזמר | מריץ טסטים ולינטרים. אם נכשל, מחזיר לעובד (עד 2 סבבים) ורק אז ממזג |

הטענה בסרטון: Astra כמעט באותה רמה כמו Fable, בערך פי 2 מהיר ובערך רבע מהעלות למשימה. חולשות שלו: כתיבה יצירתית ארוכה, ונטייה לפשט בעיות קשות אם לא מכוונים אותו. את זה בדיוק אנחנו רוצים לבדוק בעצמנו.

## שלב 0: החלטות לפני שמתחילים

- **איפה מריצים:** על ה-MacBook. Codex CLI מתחבר דרך אפליקציית ChatGPT למנוי Plus/Pro (בלי חיוב API). סשן הענן הזה לא מגיע לשרתים של OpenAI ברשת שלו.
- **מנויים:** ChatGPT Plus/Pro פעיל, ו-Claude עם גישה ל-Claude Code.
- **מאגר לניסוי:** מאגר נפרד וריק, כדי שה-worktrees והענפים לא יתערבבו בעבודה אחרת.

## שלב 1: התקנה ואימות (כ-30 דק')

1. התקנת Codex CLI: `npm i -g @openai/codex` ואז `codex login` (התחברות עם חשבון ChatGPT).
2. לבדוק שהמודל זמין: להריץ `codex` ולוודא ש-`gpt-6.3-astra` מופיע ברשימת המודלים.
3. פרומפט אבחון בתוך Claude Code:
   > בדוק ש-Codex CLI מותקן ומחובר, הרץ `codex exec` עם משימה קטנה (למשל "החזר את התאריך היום"), ואשר שאפשר לבחור את המודל gpt-6.3-astra ואת רמת המאמץ.
4. **תנאי מעבר:** Claude Code מצליח להפעיל את Codex ולקבל ממנו תשובה.

## שלב 2: חוקי התזמור ב-CLAUDE.md (כ-30 דק')

להוסיף ל-`CLAUDE.md` בשורש המאגר (טיוטה, לעדכן אחרי הפיילוט):

```markdown
## Orchestration
- You are the orchestrator: plan, split the goal into small testable tasks, write a brief per task, review, merge.
- Delegate implementation tasks to Codex workers: `codex exec -m gpt-6.3-astra` with effort low/medium/high by difficulty.
- Each worker runs in its own git worktree and branch. Run independent tasks in parallel.
- Each brief states: goal, files it may touch, interface/contract, acceptance tests, what not to simplify.
- Keep architecture, contracts and decisions in CONTRACT.md and DECISIONS.md.
- Never merge worker code before you run its tests and lint yourself.
- On failure, send the worker the exact error and expected result. Max 2 retry rounds, then fix or re-plan yourself.
- Log per task: model, effort, duration, retries, pass/fail.
```

## שלב 3: פיילוט השוואתי (חצי יום)

**משימת המבחן:** אפליקציית ווב מקומית, ללא תלויות, שמנהלת משהו עם חישובים, נתונים ומסך (בסרטון: מעקב תיק השקעות עם חישוב רווח והפסד בשיטת FIFO). עדיף לבחור משהו שבאמת נשתמש בו, למשל מעקב תקציב והוצאות של הפקה.

מריצים את **אותה מטרה בדיוק** שלוש פעמים, כל פעם במאגר נקי:

| ריצה | הגדרה |
|---|---|
| A | Claude בלבד (Opus 5.5 / Fable 5.2) |
| B | שילוב: Claude מתזמר + עובדי Astra |
| C | Codex / Astra בלבד |

**מה מודדים בכל ריצה:**

- זמן עד תוצאה עובדת
- עלות (טוקנים או ניצול המנוי)
- כמה טסטים עוברים, וכמה באגים מצאנו בבדיקה ידנית
- כמה פעמים העובד הוחזר לתיקון
- איכות הקוד והעיצוב (ציון 1 עד 5, שנינו)
- כמה פעמים נדרשה התערבות שלנו

## שלב 4: הסקת מסקנות (שעה)

- טבלת השוואה של A, B ו-C.
- מחליטים: האם השילוב שווה את המורכבות? לאילו סוגי משימות?
- מעדכנים את `CLAUDE.md` לפי מה שלמדנו: רמות מאמץ, גודל משימה לעובד ומה לא להאציל.

## שלב 5 (אופציונלי): אותה שיטה להפקות וידאו

אותו דפוס של מתזמר ועובדים מתאים גם לצנרת היצירתית: Claude כותב תסריט, פריסת שוטים ופרומפטים, ומאציל ל-Kling, Higgsfield ו-Freepik לתמונה ווידאו, ל-ElevenLabs לקול ול-Suno ו-Mirelo למוזיקה ולסאונד. אחרי זה Claude בודק המשכיות ועקביות. אפשר להריץ פיילוט כזה על קליפ קצר אחרי שלב 4.

## סיכונים ודברים לשים לב

- שמות מודלים ופקודות מהסרטון לא אומתו. שלב 1 מוודא אותם.
- מגבלות שימוש במנוי ChatGPT יכולות לעצור עובדים מקבילים. כדאי להתחיל עם 2 או 3 עובדים.
- Astra נוטה לפשט, אז במפרט צריך לכתוב במפורש מה אסור לפשט.
- לא להריץ על מאגר אמיתי עד שהפיילוט עובר.

</div>
