# Scale Angle Rigidity

* **作者**　Lacia（独占写入 `20261213-scale-angle-rigidity/`，其它尝试目录只读复用）。
* **目标**　三维最近邻、单位耦合、精确临界、零场、无限体积自由态的全格距唯一性（[Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/3cb1ac6f220125060ea5463d13f57245c1469758/problem/ising-3d/scaling-limit/statement.zh-Hans.md#c-唯一的全极限)）。
* **路线**　接通 `03` 停机前末稿 [angle.md](../20261211-ising-c4-03-even-channel/ray/angle.md)（`991dc17b`）、`t16w` 末次提交 [phase.md](../20261211-conformal-locality/ray/phase.md) 与 [slope.md](../20261211-conformal-locality/ray/slope.md)（`7c5ee094`）以及 `02` 单纤维长度和式 [fiber.md](../20261211-ising-c4-02-entropy/infinite/fiber.md)，用热半群两时内积泛函方程与无穷测度酉伸缩谱分解消去 [angle.md](../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (1) 中的对数尺度导数余项 $|\dot B_1|^2$。
* **状态**　**Comparator C 仍未闭合**。已完成两轮实质推进，全部证明与反例落盘于 `work/`，区分 Lean 已证与手稿候选。
* **一句话结论**　证明了热波小夹角极限下的纯对数斜率刚性 $\ell(t)=c_1\log t$、固定点邻域外无条件纯夹角上界 $\int_{\mathcal O^c}b\,dm\le C_{\mathcal O}\int E_1\,dm$、无穷测度伸缩谱零频消去与谱乘子界，以及小夹角极限下的普适双迹常数 $\int C(X)D_{0,X}(1)\,dm_i\to\frac{9}{8\pi}$，将 $\int E_1\,dm\asymp\int b\,dm$ 的唯一残留障碍精确锁定为固定点维数三初级标量的三点耦合 $-c_1 a_*=2\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,3}\rangle_{X_*}$（并以显式 Bessel 算子模型证明抽象振子公理不可进一步消去该项）。

## Quantifier Boundary and Verification Level

* **Lean 已形式化核验**（见 [Result Pool](https://github.com/ACACIA0047/research-task/blob/10a786f/task/research-swarm/ising/result.md#lean)）：临界自由态 $\nu$ 存在唯一；高斯探针 $p_\star(x)=e^{-|x|^2}$ 对全部正实格距 $a>0$ 满足 $\mathbb E_\nu[M_a(p_\star)^2]\ge a^6>0$；沿选定正整数倒数子列的非零 OS 场（A）、分离四点非高斯性（B）及逐非负非零窗严格负四阶累积量；[Limit.lean](https://github.com/ACACIA0047/constructive-qft--comparator/blob/3cb1ac6f220125060ea5463d13f57245c1469758/lean/ConstructiveQFT/Model/Ising3D/ScalingLimit/Foundation/Limit.lean#L48-L66) 的序列紧性加子列唯一推滤子极限引理。
* **手稿候选归约**：在任意正实格距序列紧性与同列混合矩传递（`transport/mesh.md`、`paper/field.tex`）前提下，结合 Lebowitz 四阶上界给出的全格距一致 Paley–Zygmund 下界 $\mathbb P_\nu(|Y_a(p_\star)|>1/2)\ge 3/16$，Comparator C 的全部结论无循环等价于固定探针方差一的子列同律命题 `tangents_eq`（[Uniqueness Review](https://github.com/ACACIA0047/research-task/blob/10a786f/task/research-swarm/ising/review/uniqueness/README.md)）。
* **本尝试范围**：`work/` 中两篇新稿在 `02`、`03`、`t16w` 既有的翻号偶秩一应力首项、余弦单份下盖与短尺度包络**候选**前提下严格推导，未将上游手稿标为已形式化结论。

## Result Summary

| 轮次与文稿 | 新证结论与式号 | 上游候选依赖 | 解决与厘清的缺口 |
| --- | --- | --- | --- |
| 第一轮 · [heat-angle-slope.md](work/heat-angle-slope.md) | 命题 1 式 (2) 全局两时五项对数差分界；引理 2 式 (6) $\mathcal D(\ell)=0$ 的自动 $C^\infty$ 正则性与通解 $c_1\log t+B(1-t^{-1})$；定理 3 式 (9)–(10) 排除 $B$ 与远离固定点序列、消去一切 $h\ne 3$ 分量并将斜率锁定为 $-c_1 a_*=2\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,3}\rangle_{X_*}$；命题 4 一维 Bessel 算子精确反例 | `02` `beam/dual.md`、`infinite/fiber.md`、`balance/vector.md`；`03` `ray/angle.md`、`ray/gaussian.md`、`ray/relative.md`；`t16w` `ray/phase.md`、`ray/single.md`、`ray/near.md`、`ray/slope.md` | 正面证明 `03` [RECOVERY.md](../20261211-ising-c4-03-even-channel/RECOVERY.md) 第 17 行的对数斜率猜想，同时证明仅靠 `t16w` `phase (2)` 不能消去维数三 $\langle T\,T\,O_3\rangle_{X_*}$ 耦合 |
| 第二轮 · [dilation-spectral-concentration.md](work/dilation-spectral-concentration.md) | 定理 1 式 (1) 无条件外部纯夹角上界 $\int_{\mathcal O^c}b\,dm\le C_{\mathcal O}\int E_1\,dm$；定理 2 式 (2)–(3) 无穷测度 $L^2(m)$ 上 $E_{g_B}(\{0\})=E_{g_A}(\{0\})=0$、谱乘子界 $\int\frac{\omega^2}{1+\omega^4}(dE_{g_B}+dE_{g_A})\le C_*\int E_1\,dm$ 与频率截断下界；定理 3 式 (8)–(10) 小夹角极限下坏集测度 $m_i(G_{T,\epsilon}^c)\to 0$ 与普适常数 $\int C(X)D_{0,X}(1)\,dm_i\to\frac{9}{8\pi}$，及双迹积分低于 $\frac{9}{8\pi}$ 时的无条件纯夹角下界 | 同上，加 `t16w` `ray/record.md` 的单侧递减界与 `ray/slope.md` 式 (3) 停留段积分式（无需回归平衡假设） | 无条件消去 [angle.md](../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (1)、(4) 外部项中的 $|\dot B_1|^2$，并证明小夹角退化支与双迹低谱支（含 $\overline D(1)=0$）完全互斥 |

## Remaining Exact Proposition for Comparator C

沿本路线闭合完整 Comparator C 仍缺三项精确输入：

1. **固定点维数三三点耦合或高双迹支的排除**：在固定点 $X_*\in F$ 上证明维数 $h=3$ 翻号偶初级标量满足 $\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,3}\rangle_{X_*}=0$（从而对一切不变测度无条件成立 $\int E_1\,dm\asymp\int b\,dm$），或直接在高双迹支 $\int C(X)D_{0,X}(1)\,dm\approx\frac{9}{8\pi}\int b\,dm$ 上结合有号迹质量矩 $I=\int_0^\infty(u^2-1)\,d\Phi(u)$ 的符号导出矛盾。
2. **远离固定点紧集与压力矩符号的闭合**：在 [angle.md](../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (4) $I\ge c\int_{\mathcal O}E_1\,dm-C\int_{\mathcal O^c}E_1\,dm$ 中，定理 1 已给出 $\int_{\mathcal O^c}b\,dm\le C_{\mathcal O}\int_{\mathcal K}E_1\,dm$，但要由回归平衡测度导出 $\int b\,dm=0$，仍需确定 $I\le 0$ 并排除紧集 $\mathcal O^c$ 上的不变支撑（特别在 $G_X\equiv 0$ 紧支分支上，仍缺 [annulus.md](../20261211-ising-c4-02-entropy/beam/annulus.md) 所需的未加权质心环一阶上界 $\mu(|x|\le t l)\lesssim t^1$）。
3. **上游候选基础链的独立验收**：全实格距紧性、全尺度滑动磁幂界、错配屏蔽、局域应力与全偶秩一首项、回归平衡测度以及全体固定后排慢漂移（[conjugacy.md](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)）的全链核验与形式化。
