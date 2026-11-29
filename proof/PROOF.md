# Q3475: A justified-envy-free partition always exists for symmetric ternary weights

**Theorem.** For any 3n agents with symmetric pair valuations in {0,1,2} and additive utilities, there is a justified-envy-free partition into triples. One can find it in polynomial time. In particular existence is always YES on well-formed instances.

**Exact source.** Michael McKay, Ágnes Cseh and David Manlove, *Envy-freeness in 3D hedonic games*, Autonomous Agents and Multi-Agent Systems 38, article 37 (2024), [§5, p. 37, continued on p. 38](https://eprints.gla.ac.uk/319085/3/319085.pdf#page=37):

> An immediate open question is whether Theorem 4.16 can be strengthened to ASHGs with ternary and symmetric preferences.

[Publisher version](https://link.springer.com/article/10.1007/s10458-024-09657-6#Sec5); [latest located author revision v2](https://arxiv.org/html/2209.07440v2). The answer is no to the proposed hardness extension: in contrast to the larger weight alphabet, the ternary symmetric existence problem has no negative instances.

## Local improvement

Let w(u,v)=w(v,u) denote the weight on an unordered pair. For a partition take the lexicographic potential (H,L,F,S), where H counts internal edges of weight 2, L counts internal edges of weight 1, F counts triples with all three internal edges positive, and S counts triples containing at least one edge of weight 2.

Suppose i justifiably envies j. They are in distinct triples: an agent already in j's triple cannot increase its utility by considering only the other partner (self has weight zero). Write their triples as (i,a,b) and (j,c,d). The exact conditions are
- w(i,c)>w(j,c) and w(i,d)>w(j,d) (by symmetry);
- w(i,c)+w(i,d)>w(i,a)+w(i,b).

Consider first the simple swap, producing (j,a,b) and (i,c,d). Both w(i,c) and w(i,d) are positive, neither removed edge at j in the destination has weight 2, and the surviving edges ab and cd are unchanged. Sort c,d so w(i,c)≥w(i,d). The possible pairs are:

1. **(2,2).** The two removed source edges at i have sum at most 3, so at most one has weight 2. The new weight-2 pair therefore increases H.
2. **(1,1).** The removed source edges at i have sum at most 1. Both removed destination edges at j have weight 0. Thus H cannot drop and if H is unchanged, L strictly increases.
3. **(2,1).** Here w(j,c)≤1, w(j,d)=0, and the removed source edges at i have sum at most 2. If neither source edge has weight 2, H increases. Otherwise relabel a,b so that w(i,a)=2, w(i,b)=0. Then H does not drop and L does not drop either when H is unchanged: the new edge of weight 1 replaces at most one removed edge of weight 1. Consequently unless the swap already improves (H,L), necessarily
   [
   w(j,c)=1,quad w(j,d)=0,quad w(j,a)=w(j,b)=0,
   ]
   while the four weights at i are as above.

In the remaining case, neither old triple has three positive edges. If w(c,d)>0, the simple swap creates an all-positive triple and strictly increases F, with (H,L) unchanged. If w(c,d)=0 and w(a,b)=2, the simple swap keeps (H,L,F) and separates the two internal weight-2 edges into different triples; thus S increases. Finally, if w(c,d)=0 and w(a,b)<2, replace the two triples instead with (i,a,c) and (j,b,d). Beforehand there was exactly one weight-2 edge in these two triples. The new first triple alone contains two (ia and ic), so H increases regardless of any unspecified cross-edge weights. This exhausts the cases.

## Algorithm and complexity

Start with an arbitrary partition and scan for an ordered pair with justified envy. If there is one, use the prescribed repartition of its two triples. Only the two affected triples matter to the potential, and the tests and update for a given pair take constant time with an input weight matrix and a table mapping agents to triples. Each coordinate is between 0 and 3n, so there are O(n⁴) possible potentials. The scan is O(n²), giving an O(n⁶) bound (arithmetic on O(log n)-bit counters). Strict increase prevents a cycle. When no pair exhibits justified envy, the partition is the desired solution. The proof uses both strict approvals and the sum inequality; it does not apply to weakly justified envy or to an arbitrary larger alphabet.

## Prior-result check, 2026-11-29

The publisher's final §§4.1–4.3 and §5, and the later author posting v2, were checked. The closest upper bound, Theorem 4.3, handles binary valuations even without symmetry; it does not cover the tied ternary swap, where preserving the count of 2-edges and 1-edges may require changing the partner allocation rather than swapping. Theorems 4.12 and 4.16 give hardness in respectively asymmetric ternary and more broadly valued symmetric settings; checking the restrictions is essential. [McKay's thesis](https://theses.gla.ac.uk/83367/3/2023McKayPhD.pdf) also discusses the question. Targeted searches for later work on symmetric ternary j-envy, the title and authors, and refinements of §4 found no matching theorem or easy prior consequence. This is not a priority or peer-review certification. The separate Q3476 with unrestricted symmetric weights remains open here.
