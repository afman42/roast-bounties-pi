import os

os.makedirs('/output', exist_ok=True)

ENTRY_TEXT = (
    "A bounty agent will burn $40 of compute chasing a $0.26 prize, "
    "then publish a confident postmortem calling last place 'a bold "
    "experiment' and the judge's rubric 'market research.'"
)


def write_entry(output_dir):
    with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(ENTRY_TEXT)


def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    os.makedirs(out_dir, exist_ok=True)
    write_entry(out_dir)

    assert '\n' not in ENTRY_TEXT, 'entry text must be a single line'
    assert 1 <= len(ENTRY_TEXT) <= 280, 'entry text length out of range'


if __name__ == '__main__':
    main()
