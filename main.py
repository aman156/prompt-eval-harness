from harness import evaluate_all
from test_cases import TEST_CASES

def main():
    print("=" *  55)
    print(" PROMPT EVAL HARNESS")
    print("=" *  55)

    results = evaluate_all(TEST_CASES,scorer_name="exact")

    for r in results:
        print(f"\n--- {r['version']} ---")
        for d in r['details']:
            status = "PASS" if d['passed'] else "FAIL"
            print(f"    [{status}] expected={d['expected']:10}, got={d['actual']!r}")
        print(f"    Accuracy: {r['passed']} / {r['total_cases']} = {r['accuracy']:.0%}")

    #summary ranking
    print("\n"+ "=" * 55)
    print("SUMMARY (ranked best to worst)")
    print("=" * 55)
    ranked = sorted(results,key=lambda r:r['accuracy'],reverse=True)
    for r in ranked:
        bar = "█" * int(r["accuracy"] * 20)
        print(f"    {r['version']:18} {r['accuracy']:.0%} {bar}")

if __name__ == "__main__":
    main()
