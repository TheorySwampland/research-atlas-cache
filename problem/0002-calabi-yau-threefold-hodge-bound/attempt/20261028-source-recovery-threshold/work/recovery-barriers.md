# 历史证明中必须保留的恢复障碍

日期：2026-10-28。参考版本及原文链接见 [SOURCES.md](../SOURCES.md)。本文件记录本轮精读对路线选择的影响，不把历史反例升级成对原命题的反例。

## 1. 三份指定证明分别解决了什么

| 原始证明 | 准确结果 | 对本轮的限制 |
| --- | --- | --- |
| `iterated-degree-production.md` | 当 $|H|$ 自由时，实际点吹起上可构造 nef-big $L$，$L^3=1$，但 $1\le k\le H^3+1$ 时 $h^0(kL)=\binom{k+2}{2}$，像仍是曲面；现有 packing 证书也有 $V^{3/4}$ 指数屏障 | cube 一不意味着统一倍数生成三维像；该吹起不是新的 CY 选择子。原文也未证明存在无界最小体积序列 |
| `crepant-volume-recovery.md` | 对连接有理 pencil 的整可动源端 trace $D$，完整 $|nK_{W/\mathbf P^1}|$ 的移动部回到原源端恰为 $2nD$；其饱和后完整体积是 $(2n)^3\operatorname{vol}_X(D)$ | Veronese、完整相对典范环和 log canonical model 都保留这个 trace；不能自动生产不同源端类 |
| `normal-closure-source-transfer.md` | 从实际四次正规闭包完整 pluricanonical 系统的群 norm 生产原 $X$ 上整大可动 $D_X$，并严格保留 $\operatorname{vol}_X(D_X)\le(\tau^{-1}+hm_3)^3b$ | 此处已经解决“是否有合格源端类”；缺口是该类的完整体积，不可删除 $\tau$ |

## 2. 真正丢失的是余维至少二的完整截面条件

相对典范 pencil 的精确源端描述为

$$
a_*\mathcal O_W(nK_{W/\mathbf P^1})
=\mathcal O_X(2nD)\otimes\mathfrak J_n,
\qquad
\mathfrak J_n=a_*\mathcal O_W(nE-2nB),
$$

其中 $E$ 为 canonical discrepancy，$B$ 为 pencil base 的例外除子。例外赋值的条件为

$$\operatorname{ord}_P(u)\ge n(2b_P-e_P).$$

取逐次 reflexive hull 会把 $\mathfrak J_n$ 擦掉并返回完整 $\mathcal O_X(2nD)$；这不是分次截面环整闭包保持体积的结论。新 [精确恢复阈值](intrinsic-recovery-threshold.md) 正是将这种损失改成可计算的例外系数比，并另证跨过端点时损失正体积。

## 3. 已有真实生成模型达到了临界恢复尺度

`crepant-volume-recovery.md` 并非只给形式计算。在其实际非纤维最小选择子范围中，固定 $k=1536$ 后，确实构造了 trace 为 $kH$ 的生成 pencil。记 $b=k(m-2)$，则

$$
v'=k^3V-Nb(b-2)^2,
\qquad
(L')^3=4v'+2N(b-2)^2,
$$

并有

$$7k^3V^{3/4}\le v'<17k^3V^{3/4}.$$

标记例外曲面在 semiample 模型上仍为曲面；曲线上的 boundary wall 为 $1/b$。因此光滑、Cartier canonical、固定边界分母、生成和 nef 的相对典范除子并不足以自动改善恢复尺度。

这是对**上述 pencil 方法**的实际限制。它不是满足新四次正规闭包所有额外假设的反例，更不是无界 CY 序列。不能以它否定本轮实际分歧重数或最小性路线。

## 4. 旧固定源反例的适用边界

`quotient-mmp-volume-transfer.md` 的双覆盖族在一个固定 CY 源端的点吹起上有

$$
\operatorname{vol}(K_{Y_m})/2=d(15m^2+15m+35),
\qquad
\operatorname{vol}(\pi_*L_m)=d(m+3)^3.
$$

这确实排除了“自然 pushforward 的完整体积与 cover 体积有无条件统一线性比较”。但源端是固定的，已有固定小 ample 类；这些放大的类不是新的实际最小选择子，也未带有本轮规定的 quartic $U/A$ 数据。故它不能排除存在更好源端类、最小性特有的阈值下界或统一 Hodge 上界。

## 5. 当前交接已经处理过的部分

后续 `quartic-threshold-ray.md` 和 `transfer-threshold-production.md` 已在实际四源共同覆盖上消去所有正 canonical-moving degree 的 $\mathbf P^2$、normal bundle $\mathcal O(-1)$，同时保留四个源端映射、同一个 $D_X$ 及完整 canonical volume 预算。留下的 canonical moving divisor 允许有限基点。

本轮没有重新解消这些有限基点来制造新的低 cube。新阈值笔记直接拉回所产生的 nef Cartier 除子，比较其完整分次系列，并证明实际 cleanup 对光滑恢复参数的单调性。曲线、奇异覆盖纤维及其他例外构型仍未被统一消去。

当前交接还记录了另一条 polarized-adjoint 最小值 $\beta$ 路线，其次级 nef cube 已降到一，或二至二十六且无截面。那是不同的已完成归约，不把它的辅助 nef cube 当成这里的 $\mu_{\mathrm{mov}}$。本轮依用户要求集中于源端恢复，不重复已经关闭的大 cube 分支。

## 6. 本轮新推导的位置

新的 [源端分歧提取](source-branch-recovery.md) 直接在原 CY 上从整 big 分歧除子构造整大可动除子，因此不会遇到“源端对象不合格”的问题。但其体积仍由真实源端分歧奇性控制。

新的 [实际基点交损失](branch-base-defect.md) 将最小性和四次惯性数据结合：小的目标分歧 degree 与大的源端交数之间，必须保留标记点重数和其余全部基点交修正。这条约束说明应该在哪里寻找新几何，而没有假设所需上界已经成立。
