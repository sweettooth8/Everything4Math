# Six-Move Academic Abstract Framework

Use this framework whenever drafting, restructuring, polishing, or auditing a
paper abstract (both English top-journal manuscripts and Chinese academic
papers).

## 1. The Six Moves and Proportion Budget

Target a single cohesive paragraph of **150--250 words** (6--9 sentences; or
~250--400 Chinese characters for Chinese venues). Guard against top-heavy
literature review by keeping **Moves 1--4 to ~35--40%** and **Moves 5--6 to
~60--65%** of the abstract.

| Move | Core Role | Sentence Budget | What to Include | What to Avoid |
| :--- | :--- | :--- | :--- | :--- |
| **1. Problem Background** (问题背景) | Establish why the problem is fundamental and urgent | 1 sentence | Concrete scientific/engineering stakes and the exact mathematical or computational problem being addressed. | Empty hype (*"is a very important and urgent problem"*, *"has attracted widespread attention"*). Show importance via concrete domain stakes. |
| **2. Classical Methods** (成熟方法) | Anchor the established baseline paradigm | 0.5--1 sentence | Dominant classical paradigm and what it reliably achieves (or its inherent structural ceiling). | Exhaustive taxonomy or naming individual authors/citations. |
| **3. Recent Advances** (新进展) | Acknowledge state-of-the-art progress by others | 0.5--1 sentence | How recent methods overcame classical barriers (e.g., new formulations, relaxations, learning/surrogate or multiscale ideas). | Vague praise (*"many new methods have been proposed"*); name the concrete class of recent advances. |
| **4. Limitations of Recent Methods** (新方法不足) | Pinpoint the exact open gap | 1 sentence | Sharp, objective bottleneck in recent methods (e.g., missing stability/convergence theory, restrictive assumptions, ill-conditioning, high cost, poor scalability). | Dismissive tone or listing 5 unrelated flaws; isolate the exact 1--2 bottlenecks our method solves. |
| **5. Proposed Method** (本文最新方法) | Present our method and its key mechanism | 1.5--2 sentences | Clear name/characterization of our approach + the core mathematical or algorithmic mechanism that directly resolves Move 4. | Buzzwords without mechanism (*"a novel and effective framework"* without explaining *how* it fixes Move 4). |
| **6. Theory & Numerical Validation** (理论与实验) | Substantiate completeness/elegance (theory) and feasibility/efficiency (numerics) | 2--3 sentences | **6a Theory**: concrete guarantees (well-posedness, uniqueness, stability, convergence rate, sharp bounds, complexity, relaxed assumptions). **6b Numerics**: representative benchmarks and quantitative/comparative metrics (accuracy, noise robustness, speedup, scalability) corroborating the theory. | Vague self-praise (*"complete and elegant theory"*, *"promising results"*); software/solver product names (`MATLAB`, `Python`, `ode15s`, etc.). |

## 2. Core Quality Guardrails

1. **Gap-to-Method Alignment (痛点与方法强闭环)**: Every limitation named in
   Move 4 must be directly addressed by the mechanism in Move 5 and verified in
   Move 6. Cut any motivation that does not connect to the proposed method.
2. **Show, Don't Boast (用事实替代形容词)**:
   - Convey *urgency/importance* through concrete impact or foundational status.
   - Convey *theoretical completeness & elegance* through tight, quantitative
     theorems (e.g., optimal convergence rate under weakened regularity,
     explicit stability constants, unified analysis).
   - Convey *numerical feasibility & efficiency* through concrete regimes (e.g.,
     high noise, 3D geometry, stiff/high-frequency regimes, orders-of-magnitude
     cost reduction).
3. **Strict-Limit Compression (≤150 词无损压缩)**: When a journal enforces a
   tight word cap, merge **Moves 2 + 3** into one contrastive sentence and keep
   Move 4 as a crisp pivot clause—never delete a logical beat from the 6-move
   chain.
4. **Self-Contained Abstract Hygiene**: Avoid raw `\cite{...}` keys unless
   explicitly permitted by the venue, minimize undefined mathematical symbols
   and display equations, and keep terminology consistent with the Introduction.
5. **No Software/Solver Names**: In Move 6b, describe numerical verification
   purely in algorithmic and quantitative terms (consistent with Rule 1).

## 3. Concise Transition Patterns (Reference Only — Vary Naturally)

### English (Top-Journal Style)
- **Move 1**: *Accurate/Reliable recovery of [X] is central to [application], where [concrete challenge/stakes].*
- **Move 2 → 3**: *Classical [old paradigm] methods [strength], whereas recent [new paradigm] approaches have substantially improved [aspect] by [idea].*
- **Move 4**: *Nevertheless, these recent methods still suffer from [specific theoretical/computational bottleneck], particularly when [regime].*
- **Move 5**: *In this paper, we propose [our method], which [key mathematical/algorithmic mechanism] to directly overcome [bottleneck].*
- **Move 6a (Theory)**: *Theoretically, we establish [well-posedness / stability / optimal convergence rate / complexity bound] under [relaxed/mild assumptions].*
- **Move 6b (Numerics)**: *Numerical experiments on [representative benchmarks] corroborate the theoretical estimates and demonstrate [accuracy, robustness, and computational efficiency gains] over existing approaches.*

### Chinese (中文顶刊/学位论文风格)
- **第 1 步（问题背景）**：*[X 问题]在[核心应用领域]中具有关键作用，其高效精确求解面临[具体挑战]。*
- **第 2 → 3 步（成熟方法 → 新进展）**：*经典的[旧方法]虽具有[优势]，但在[场景]中受限于[瓶颈]；近年来，[新方法范式]通过[核心思路]显著提升了[某方面性能]。*
- **第 4 步（新方法不足）**：*然而，现有前沿方法在[具体条件/高维/强噪声等场景]下仍存在[理论缺失或计算瓶颈]。*
- **第 5 步（本文最新方法）**：*为此，本文提出一种[本文方法名称]，通过[核心数学/算法机制]直接化解上述瓶颈。*
- **第 6 步（理论与实验）**：*理论上，我们严格证明了该方法的[适定性/稳定性/最优收敛阶/复杂度界]；数值实验在[典型基准算例]上验证了理论分析的准确性，并表明该方法在精度、鲁棒性与计算效率上均显著优于现有方法。*

## 4. Pre-Delivery Abstract Audit Checklist

Before presenting a drafted or polished abstract to the user, verify:
- [ ] All 6 moves appear in strict logical order: `Background → Classical → Recent → Gap → Ours → Theory + Numerics`.
- [ ] Moves 1--4 occupy ~35--40% and Moves 5--6 occupy ~60--65% of total length.
- [ ] Move 4's limitation maps 1-to-1 to Move 5's mechanism (no broken logic).
- [ ] Move 6 explicitly covers both theoretical guarantees and numerical validation (or notes if a purely theoretical/numerical paper intentionally omits one).
- [ ] Zero hype clichés (*"very important"*, *"urgent"*, *"elegant"*, *"superior"*) and zero software/solver product names.
- [ ] Single cohesive paragraph within the target venue's word limit, free of raw citations and undefined notation.
