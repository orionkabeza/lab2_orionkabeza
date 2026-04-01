import csv
import sys
import os
import time

# ═══════════════════════════════════════════════════════════════════
#   DATA DETECTIVE — African Leadership University
#   Lab 2: The Social Media Data Detective
#   BSE Year 1 Trimester 2
#
#   Approach: An interactive, menu-driven "case file" investigation
#   tool. Each Quest is a "case" the detective can open. Results are
#   printed as styled case reports. The user navigates freely instead
#   of the script running top-to-bottom automatically.
#
#   Custom algorithms used:
#     - Quest 2 (find max): manual loop with a running champion variable
#     - Quest 3 (sort)    : Selection Sort — finds the minimum index
#                           each pass, then swaps it into position.
#   Forbidden built-ins (.sort, sorted, max) are NOT used anywhere.
# ═══════════════════════════════════════════════════════════════════

DIVIDER  = "═" * 62
THIN_DIV = "─" * 62


# ──────────────────────────────────────────────────────────────────
#  DISPLAY HELPERS
# ──────────────────────────────────────────────────────────────────

def banner():
    """Prints the opening title card."""
    print("\n" + DIVIDER)
    print("    SOCIAL MEDIA DATA DETECTIVE  ")
    print("      African Leadership University — BSE Y1 T2")
    print(DIVIDER)


def section(title):
    """Prints a styled section header."""
    print(f"\n{'─'*62}")
    print(f"  CASE FILE: {title.upper()}")
    print(f"{'─'*62}")


def slow_print(text, delay=0.012):
    """Prints text character-by-character for a typewriter effect."""
    for ch in text:
        print(ch, end='', flush=True)
        time.sleep(delay)
    print()


# ──────────────────────────────────────────────────────────────────
#  QUEST 0 — DATA LOADING
# ──────────────────────────────────────────────────────────────────

def load_raw_data(filename):
    """
    Loads the CSV file into a list of dictionaries exactly as-is
    (messy, uncleaned). Exits with a clear message if missing.
    """
    if not os.path.exists(filename):
        print(f"\n  [ERROR] Dataset not found: '{filename}'")
        print("  Make sure twitter_dataset.csv is in the same folder.")
        sys.exit(1)

    raw_tweets = []
    with open(filename, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            raw_tweets.append(row)

    return raw_tweets


# ──────────────────────────────────────────────────────────────────
#  QUEST 1 — DATA AUDITOR (Handle Missing Fields)
# ──────────────────────────────────────────────────────────────────

def clean_data(tweets):
    """
    Loops through the raw tweet list and:
      • Removes any tweet where 'Text' is empty or missing entirely.
      • Replaces blank 'Likes' or 'Retweets' with '0'.
    Returns the cleaned list and a report dictionary.
    """
    clean   = []          # tweets that survive the audit
    removed = 0           # tweets dropped (no Text)
    fixed   = 0           # tweets patched (missing Likes / Retweets)

    for tweet in tweets:
        text_value = tweet.get('Text', '').strip()

        # Drop tweets with no text at all
        if not text_value:
            removed += 1
            continue

        # Patch missing or blank numeric fields with '0'
        patched = False
        if tweet.get('Likes', '').strip() == '':
            tweet['Likes'] = '0'
            patched = True
        if tweet.get('Retweets', '').strip() == '':
            tweet['Retweets'] = '0'
            patched = True

        if patched:
            fixed += 1

        clean.append(tweet)

    return clean, {'removed': removed, 'fixed': fixed}


def run_quest_1(raw_dataset):
    """Runs Quest 1 and returns the cleaned dataset."""
    section("Quest 1 — The Data Auditor")
    slow_print("  Scanning dataset for corrupted or incomplete records...")
    time.sleep(0.3)

    cleaned, report = clean_data(raw_dataset)

    print(f"\n  Raw records loaded    : {len(raw_dataset)}")
    print(f"  Removed (no text)     : {report['removed']}")
    print(f"  Patched (0 filled in) : {report['fixed']}")
    print(f"  Clean records ready   : {len(cleaned)}")
    print(f"\n  AUDIT COMPLETE. Dataset is ready for analysis.")

    return cleaned


# ──────────────────────────────────────────────────────────────────
#  QUEST 2 — VIRAL POST (Find Maximum Likes — no max())
# ──────────────────────────────────────────────────────────────────

def find_viral_tweet(tweets):
    """
    Finds the tweet with the highest number of Likes by keeping a
    'champion' variable that is updated whenever a higher value is
    found. No max() function is used.

    Algorithm:
      1. Assume the first tweet is the current champion.
      2. Loop through the rest.
      3. If a tweet's Likes > champion's Likes, that tweet becomes
         the new champion.
      4. After the loop, the champion holds the viral tweet.
    """
    if len(tweets) == 0:
        return None

    # Step 1 — crown the first tweet as the initial champion
    champion = tweets[0]

    # Step 2 & 3 — challenge the champion with every other tweet
    i = 1
    while i < len(tweets):
        challenger_likes = int(tweets[i]['Likes'])
        champion_likes   = int(champion['Likes'])

        if challenger_likes > champion_likes:
            champion = tweets[i]   # a new champion is crowned

        i += 1

    return champion


def run_quest_2(clean_dataset):
    """Runs Quest 2 and prints the viral tweet report."""
    section("Quest 2 — The Viral Post")
    slow_print("  Scanning all records for the post with peak engagement...")
    time.sleep(0.3)

    viral = find_viral_tweet(clean_dataset)

    if not viral:
        print("  No tweets available to analyse.")
        return

    print(f"\n  {'─'*58}")
    print(f"  USERNAME  : {viral.get('Username', 'Unknown')}")
    print(f"  LIKES     : {int(viral['Likes']):,}")
    print(f"  RETWEETS  : {int(viral.get('Retweets', '0')):,}")
    print(f"  {'─'*58}")
    # Word-wrap the tweet text at 55 characters
    text = viral.get('Text', '')
    words = text.split()
    line  = "  TEXT      : "
    for word in words:
        if len(line) + len(word) + 1 > 68:
            print(line)
            line = "             " + word + " "
        else:
            line += word + " "
    print(line)
    print(f"  {'─'*58}")
    print(f"\n  VERDICT: This is the most viral post in the dataset.")


# ──────────────────────────────────────────────────────────────────
#  QUEST 3 — ALGORITHM BUILDER (Selection Sort — no .sort())
# ──────────────────────────────────────────────────────────────────

def custom_sort_by_likes(tweets):
    """
    Sorts the tweet list in descending order of Likes using
    Selection Sort. No .sort() or sorted() is used.

    How Selection Sort works (descending):
      • Divide the list into a 'sorted' left portion and an
        'unsorted' right portion.
      • In each pass, scan the unsorted portion to find the
        index of the tweet with the HIGHEST likes.
      • Swap that tweet into the first position of the unsorted
        portion (growing the sorted portion by one).
      • Repeat until the entire list is sorted.

    Time complexity: O(n²) — acceptable for educational purposes.
    """
    n = len(tweets)

    # Outer loop: the boundary between sorted / unsorted moves right
    for sorted_end in range(n - 1):

        # Assume the first unsorted tweet is the current maximum
        max_index = sorted_end

        # Inner loop: find the true maximum in the unsorted portion
        for scanner in range(sorted_end + 1, n):
            if int(tweets[scanner]['Likes']) > int(tweets[max_index]['Likes']):
                max_index = scanner

        # Swap the found maximum into the sorted boundary position
        if max_index != sorted_end:
            tweets[sorted_end], tweets[max_index] = \
                tweets[max_index], tweets[sorted_end]

    return tweets


def run_quest_3(clean_dataset):
    """Runs Quest 3, sorts the dataset, and prints the Top 10."""
    section("Quest 3 — The Algorithm Builder (Top 10 Most Liked)")
    slow_print("  Running Selection Sort on entire dataset...")
    slow_print("  (This may take a moment on large datasets)")
    time.sleep(0.2)

    sorted_tweets = custom_sort_by_likes(clean_dataset)

    print(f"\n  {'Rank':<5} {'Username':<20} {'Likes':>10}  {'Retweets':>10}")
    print(f"  {'─'*4} {'─'*20} {'─'*10}  {'─'*10}")

    top_10 = sorted_tweets[:10]       # slice the top 10
    rank = 1
    for tweet in top_10:
        username  = tweet.get('Username', 'Unknown')[:20]
        likes     = int(tweet['Likes'])
        retweets  = int(tweet.get('Retweets', '0'))
        print(f"  {rank:<5} {username:<20} {likes:>10,}  {retweets:>10,}")
        rank += 1

    print(f"\n  ALGORITHM: Selection Sort  |  Complexity: O(n²)")
    print("  Sorted {0} tweets to surface the top 10.".format(len(sorted_tweets)))

    return sorted_tweets   # return so Quest 4 can use the sorted list


# ──────────────────────────────────────────────────────────────────
#  QUEST 4 — CONTENT FILTER (Keyword Search)
# ──────────────────────────────────────────────────────────────────

def search_tweets(tweets, keyword):
    """
    Iterates through every tweet and appends any tweet whose Text
    field contains the keyword (case-insensitive) to a new list.
    Uses .append() and len() as required.
    """
    keyword_lower = keyword.lower()
    matches = []                        # brand new list for results

    for tweet in tweets:
        text = tweet.get('Text', '').lower()
        if keyword_lower in text:
            matches.append(tweet)       # collect matching tweets

    return matches


def run_quest_4(clean_dataset):
    """Runs Quest 4 — prompts user for keyword and shows matches."""
    section("Quest 4 — The Content Filter")

    keyword = input("\n  Enter a keyword to search for: ").strip()
    if not keyword:
        print("  No keyword entered. Returning to menu.")
        return

    slow_print(f"  Scanning {len(clean_dataset):,} tweets for '{keyword}'...")
    time.sleep(0.2)

    matches = search_tweets(clean_dataset, keyword)

    print(f"\n  Keyword   : '{keyword}'")
    print(f"  Matches   : {len(matches)} tweet(s) found")

    if len(matches) == 0:
        print("  No tweets matched that keyword.")
        return

    # Show up to 5 preview results so the output stays manageable
    preview_count = 5 if len(matches) > 5 else len(matches)
    print(f"\n  Showing first {preview_count} of {len(matches)} matches:\n")

    for i in range(preview_count):
        t = matches[i]
        print(f"  [{i+1}] @{t.get('Username','?')}  |  "
              f"Likes: {int(t.get('Likes','0')):,}")
        # Truncate long tweets for readability
        text_preview = t.get('Text', '')[:120]
        if len(t.get('Text', '')) > 120:
            text_preview += "..."
        print(f"       {text_preview}")
        print()


# ──────────────────────────────────────────────────────────────────
#  INTERACTIVE MENU (the "Detective HQ")
# ──────────────────────────────────────────────────────────────────

def print_menu(cleaned):
    """Prints the main investigation menu."""
    status = "READY" if cleaned else "⚠ Run Quest 1 first to clean the data"
    print(f"\n{THIN_DIV}")
    print(f"  DETECTIVE HQ  —  Dataset status: {status}")
    print(THIN_DIV)
    print("  [1]  Quest 1 — Data Audit    (clean missing fields)")
    print("  [2]  Quest 2 — Viral Post    (find highest Likes)")
    print("  [3]  Quest 3 — Top 10 Sort   (Selection Sort)")
    print("  [4]  Quest 4 — Keyword Hunt  (search & extract tweets)")
    print("  [0]  Exit investigation")
    print(THIN_DIV)


def main():
    banner()
    slow_print("\n  Welcome, Detective. Your case file is loading...\n")

    filename = "twitter_dataset.csv"

    # Load the raw, uncleaned data once
    raw_dataset   = load_raw_data(filename)
    clean_dataset = None     # will be populated after Quest 1

    print(f"  Loaded {len(raw_dataset):,} raw tweets from '{filename}'.")
    print("  Run Quest 1 to clean the data before running other quests.")

    while True:
        print_menu(clean_dataset)
        choice = input("  Your choice: ").strip()

        if choice == '1':
            clean_dataset = run_quest_1(raw_dataset)

        elif choice == '2':
            if not clean_dataset:
                print("\n  [!] Please run Quest 1 first to clean the data.")
            else:
                run_quest_2(clean_dataset)

        elif choice == '3':
            if not clean_dataset:
                print("\n  [!] Please run Quest 1 first to clean the data.")
            else:
                clean_dataset = run_quest_3(clean_dataset)

        elif choice == '4':
            if not clean_dataset:
                print("\n  [!] Please run Quest 1 first to clean the data.")
            else:
                run_quest_4(clean_dataset)

        elif choice == '0':
            print(f"\n{DIVIDER}")
            print("  Case closed. Good work, Detective.")
            print(DIVIDER + "\n")
            sys.exit(0)

        else:
            print("\n  [!] Invalid choice. Enter 1, 2, 3, 4, or 0.")


if __name__ == "__main__":
    main()
