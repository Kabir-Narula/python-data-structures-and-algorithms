import re, pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
pairs = {
 'site/docs/K-Augmented-Data-Structures/intro-to-augmented-data-structures.md': ['code/K-Augmented-Data-Structures/stick_demo.py','code/K-Augmented-Data-Structures/order_statistic_bst.py'],
 'site/docs/K-Augmented-Data-Structures/balance.md': ['code/K-Augmented-Data-Structures/tree_balance.py'],
 'site/docs/K-Augmented-Data-Structures/avl.md': ['code/K-Augmented-Data-Structures/avl_tree.py'],
 'site/docs/K-Augmented-Data-Structures/red-black.md': ['code/K-Augmented-Data-Structures/red_black_tree.py'],
 'site/docs/L-2-3-Trees/two-three-trees.md': ['code/L-2-3-Trees/two_three_tree.py'],
 'site/docs/M-Complexity-Theory/intro-to-complexity-theory.md': ['code/M-Complexity-Theory/subset_sum.py','code/M-Complexity-Theory/halting_problem.py'],
 'site/docs/N-Appendix/mathematics-review.md': ['code/N-Appendix/math_identities.py'],
}
for md, codes in pairs.items():
    text = pathlib.Path(md).read_text(encoding='utf-8')
    src = '\n'.join(pathlib.Path(c).read_text(encoding='utf-8') for c in codes)
    lines = {l.strip() for l in src.splitlines()}
    for block in re.findall(r'```python\n(.*?)```', text, re.S):
        for l in block.splitlines():
            if l.strip() and l.strip() not in lines:
                print(md.split('/')[-1], 'MISSING:', l)
print('done')
