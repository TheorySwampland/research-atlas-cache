# 多少份独立的原双源电流能首次接通

在同一有限零场自由铁磁图、同一非零非负磁窗 \(F\) 上，按原二点权抽取一对有序磁端，再取一份带这对源的整数电流。重复这一整项试验 \(k\) 次，彼此独立，记这些带标电流为 \(R_1,\ldots,R_k\)。\(C_{ij}\) 表示四个标记在 **\(R_i+R_j\)** 的正支撑中同分量。每个指标只用指定的两份电流判断。余下各流的边都不参加这次判定。记
\[
 d=-\frac{\kappa_4(F)}{\langle F^2\rangle^2},\qquad
 \ell=\frac{\kappa_6(F)}{10d\,\langle F^2\rangle^3},\qquad
 Z_k=\sum_{i<j}{\bf1}_{C_{ij}},\qquad
 \lambda_k=E Z_k={k\choose2}d/2 .
\]
沿 \(d\to0\) 的任意序列，\(k\asymp d^{-1/2}\) 时，以一致正概率在这些原双流中找到接通。若 \(k\sqrt d\to0,\ k\ge2\)，则 \(P(Z_k>0)\sim\lambda_k\)。若 \(k\sqrt d\to\infty\)，则 \(Z_k/\lambda_k\to1\) 于均方。另在 \(\ell=o(\sqrt d)\)、\(k\sqrt d\to t\in(0,\infty)\) 的序列上，\(Z_k\) 依全变差收敛到均值 \(t^2/4\) 的 Poisson 律。每份电流只有原来两枚磁端。此前[双多源试验](mixed-source.md)按各组的高阶自旋矩抽端，这里每个被检的四端配对都保留原二点乘积律。

## 固定第一份完整整数电流

令 \(P_2\) 表示上述**一份**带标双源电流的律。给定完整的 \(R\sim P_2\)，包括它的两端和所有键的整数，取独立的 \(S\sim P_2\)。写 \(p(R)=P_S(C(R,S)\mid R)\)。另取一份普通真空电流 \(n_0\)，令 \(K\) 为 \(R+n_0\) 中载红标的完整分量，在 \(D=H-K\) 上仅保留原窗的幸存系数。则
\[
 p(R)=E_{n_0}\!\left[1-\frac{\langle F^2\rangle_D}{\langle F^2\rangle_H}
                    \,\middle|\, R\right].                              \tag{1}
\]
为证，对固定红流按蓝侧的整数权枚举。红流本身连通它的两个标记，重合时取该标记所在的分量。先在蓝真空律按红标分量分组。记录 \(K\)、全部触边及内部蓝流。跨界边两色皆无正整数；余域蓝流可以任取真空，权和为 \(Z_D(\varnothing)\)，这里 \(Z_D(A)\) 表示带源 \(A\) 的电流权和。改为蓝双源且要求四标未接通时，两个蓝标都须在 \(D\)。其余域权和变成
\(\sum_{x,y\in D} f_x f_y Z_D(\{x\}\mathbin\triangle\{y\})
=Z_D(\varnothing)\langle F^2\rangle_D\)。
蓝侧整图归一相应多出 \(\langle F^2\rangle_H\)。红流已全部固定，包括余域内的中性红分量，在这次换算中没有改动。逐组求和给 \(1-p(R)\)。蓝标重合或红蓝共用一站时也按标签计算；前者容许在余域，后者必已接通。此证明只在辅助期望中使用一份普通真空。

由 [原根的六阶分解 (1)](root-magnetic-loss.md)、条件 Jensen 及换源，
\[
 E p(R)=d/2,\qquad
 P(C_{12}\cap C_{13})=E p(R_1)^2
        \le \frac{\kappa_6(F)}{12\langle F^2\rangle^3}
        =\frac56\,d\ell,\qquad d/3\le\ell\le\sqrt{d/3}.                 \tag{2}
\]
中间等式因为第二、第三流给定第一流后独立。它约束罕见的一份红流被很多蓝流反复命中时所占的原磁权。没有共享指标的两次判定则完全独立。

## 首次接通与计数律

由 (2) 对所有 \(k\ge2\) 有
\[
 \operatorname{Var}Z_k\le\lambda_k+6{k\choose3}\frac56\,d\ell,\qquad
 E{Z_k\choose2}\le C(k^4d^2+k^3d\ell).                                 \tag{3}
\]
前式使用每组三指标给三对不同共享指标；后式另加上无公共指标的独立对。稀疏范围用 \(\lambda_k-E{Z_k\choose2}\le P(Z_k>0)\le\lambda_k\)。在 \(k\sqrt d\) 有正的固定上下界时，(3) 给 \(E Z_k^2\le C\) 且 \(E Z_k\ge c\)，故二阶矩给首次接通的概率下盖。\(k\sqrt d\to\infty\) 时由 (3) 有 \(\operatorname{Var}Z_k/\lambda_k^2=O((k^2d)^{-1}+(k\sqrt d)^{-1})\)。

对 Poisson 结论，在指标边 \(\{i,j\}\) 上取包含自身及一切共享指标边的依赖邻域，大小 \(2k-3\)。该边事件与邻域外的整个指标族独立。Arratia–Goldstein–Gordon 定理 1 的三项费用分别满足 \(b_1\le Ck^3d^2,\ b_2\le Ck^3d\ell,\ b_3=0\)，其中 \(b_2\) 正是 (2) 的共享指标费用。故与均值 \(\lambda_k\) 的 Poisson 律的全变差距离至多 \(Ck^3(d^2+d\ell)\)。在所给假设下趋零，再由 \(\lambda_k\to t^2/4\) 得结论。[原定理 §2](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/AGG-1.pdf)

一般图在临界样本数上也能出现另一种计数律。取[单根核验中的零耦合窗](root-magnetic-loss.md)，一站的归一平方权为 \(v\)，另 \(n\) 站各为 \((1-v)/n\)，其中 \(v\downarrow0,\ nv^2\to\infty\)。每份原流的两枚端点重合，两份接通恰为选中同站。此时 \(d\sim2v^2\)。若 \(k\sqrt d\to t>0\)，选中大站的次数趋于 \(N\sim\operatorname{Pois}(t/\sqrt2)\)，其余站上接通对数的期望至多 \(k^2/(2n)\to0\)。所以 \(Z_k\) 趋于 \(\binom N2\)，它取值为二的概率为零。这验证了同一首次接通尺度上可以有成组的接通。

## 三维原窗的端距

在剩余 \(p_*=3/2\) 分支，固定原体窗的候选列满足 \(\chi_W=W^{3/2+o(1)}\)、\(d_W^{-1}=W^{o(1)}\)。逐宽先取充分大的有限自由宿主使其方差、\(d\) 与原无限态值之比趋一。取 \(k\asymp d^{-1/2}\)。全部 \(k\) 对相互独立，每站的单端概率至多 \(C_f W^{-3}\)。同对两端须按实际截断二点和计费。因此
\[
 P\big(\min_{\alpha<\beta}|x_\alpha-x_\beta|_\infty\le r\big)
 \le C_f\left[k\frac{\chi_{O(1+r)}}{\chi_W}
             +k^2\left(\frac{1+r}{W}\right)^3\right].
\]
两个槽同站也在此事件中。取 \(r=W^{1-\epsilon}\) 后右端对每个固定 \(\epsilon>0\) 趋零，再对角选出 \(r_W=W^{1-o(1)}\)。因而以一致正概率，全部 \(2k\) 枚原磁端彼此至少相隔 \(r_W\)，且存在两份电流只用自己的原并图就接通。预定一对的接通率仍恰为 \(d/2\)；从自由选择一对返回指定一对，需计入 \({k\choose2}\) 的试验数。[磁端分布与逐宽幂界](many-mark-current.md)

[逐红流有理数核验](check_independent_pair_collision.py)在三档不同耦合的三角自由图，以非均匀窗枚举红侧所有合法的有序标记和支撑类，逐一比较独立蓝双源的接通率与红流加真空的删域读数。相同支撑与奇偶类的所有确切正整数在这两个事件中等价。程序亦核对相邻两指标的联合率与 (2)、(3)。[输出](../output/independent-pair-collision.txt)
