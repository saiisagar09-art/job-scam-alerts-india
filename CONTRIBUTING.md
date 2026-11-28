# Contributing to Job Scam Alerts India

Thank you for helping people stay safe! You can contribute **entirely in your browser**, with no coding needed.

## What we accept

1. **A company's official fraud warning page**: a page on the company's *own* website explaining how its real recruitment works or warning about fake offers.
2. **A new scam pattern**: a type of job scam that isn't described yet, explained in general terms (how it works, and when to stop).
3. **Corrections**: a moved link, an outdated helpline, or a clearer explanation.
4. **Translations**: the guide in Hindi, Kannada, Tamil, Telugu, Marathi, Bengali and other languages.

## What we never accept

- **Phone numbers, names, photos or social media profiles of individuals.** Scammers use stolen numbers and real people's identities, so publishing them can hurt innocent people. Report them to [Chakshu](https://sancharsaathi.gov.in/sfc/) or [cybercrime.gov.in](https://cybercrime.gov.in/) instead.
- **Accusations against a company without an official source.** If you think a company is fake, open an issue with your evidence and a maintainer will review it.
- **Links that aren't on the company's own website** (no news articles, blogs, LinkedIn posts or YouTube videos in the company table).
- **Screenshots containing anyone's personal details**, including your own. Cover them up first.

## Add a company's fraud warning in 6 steps

1. Open [README.md](README.md) and click the **pencil icon ✏️** (top right of the file). GitHub will ask to **fork** the repository. Click the green button; this makes your own copy and is safe.
2. Scroll to the table under **Check the company's own fraud warning**.
3. Add one new line **in alphabetical order** by company name, in exactly this format:

   ```markdown
   | Company Name | What the warning says, in a few words | [Read warning](https://company.com/fraud-alert) |
   ```

   - **What the company says:** summarise only what the page actually says, for example "No fee at any stage". Don't add your own opinions.
   - **Official warning:** always written as `[Read warning](https://...)`, linking to the company's own website.
4. Scroll down, write a short title like `Add Genpact fraud warning`, and click **Propose changes**.
5. Click **Create pull request**.
6. An automatic check runs. If it shows a ❌, click **Details**: it tells you exactly which line to fix. A maintainer will review and merge it.

## Add a new scam pattern

Edit README.md the same way and add a new numbered section under **Common job scams in India**, following the same format:

- **How it works:** two to four sentences, in plain language.
- **Stop when:** the moment someone should walk away.
- If there's an official warning about it (government, police, bank or RBI), link to it.

Keep it general: describe the trick, not the people.

## Can't make a pull request?

[Open an issue with the form](https://github.com/saiisagar09-art/job-scam-alerts-india/issues/new/choose) and a maintainer will add it.

Be kind to people who share their stories here. Anyone can be fooled by a good scam, and speaking up helps others.
