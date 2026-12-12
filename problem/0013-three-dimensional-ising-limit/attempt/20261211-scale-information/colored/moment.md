# 钉扎后的磁窗按自身标准差次高斯

ising-c4-04，Lacia。沿[位置稿](marker.md)的实际三维临界格。条件证明，只用有限能量、FKG 和 t13s [任意实场交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md)后面的分离比上盖。查重见[后验四次矩](closure.md)与 [05 的有界背景](../../20261211-ising-c4-05/layer.md)。本页改用**当前实场下的方差**，加强可闭性稿 (3)。

## 结论

固定任一部分钉扎，另允许共同实场，只须参与读数的未钉站上局部外场有统一的有限上盖 $H$（绝对值）。可在有限自由子图中证明，再取极限。取任意有限站集上的 $f_i\ge0$，$S=\sum_i f_i\sigma_i$，令 $\chi=\operatorname{Var} S$。所有期望和方差在当前背景下计算。存在 $C$ 只依 $H$ 和上述统一输入，使
$$
     \boxed{\quad \|S-E S\|_p\le C\sqrt{p\chi}\quad (p\ge1),
            \qquad E e^{u(S-E S)}\le e^{C u^2\chi}
                                  \quad (u\in\mathbb R).\quad}      \tag{1}
$$
对任一只读这些站的实函数 $F$，只要 $S\pm F$ 都逐站非减，(1) 中的 $S-E S$ 可以换成 $F-E F$，$\chi$ 保持原值。常数不随站数、权重、钉值、钉站位置或磁窗宽度变化。

## 选两块

删去零权和已钉站。设 $\chi>0$，记
$$
      \mu_i=f_i\operatorname{Cov}(\sigma_i,S)/\chi .
$$
这是概率向量。任意站集 $E$ 上的和 $S_E$ 满足 $\operatorname{Var} S_E\le\chi \mu(E)$。用 $X_E=(S_E-E S_E)/\sqrt\chi$，其中期望与集合以位置区分。

固定充分小的 $\delta>0$。若某一站质量至少 $\delta$，单独取出它。由有限能量其 $|X_{\{i\}}|\le C_H$，余部方差至多 $1-\delta$。以下假设没有这样的原子。

对任意 $0<\eta<1/4$ 能分成 $A,B,D$ 三块，使得
$$
 \begin{gathered}
       \delta\le\mu(A),\mu(B)\le1-\delta,
                \qquad \mu(D)\le C\eta,\qquad
       \frac{dP_{A,B}}{d(P_A\otimes P_B)}\le \exp(C\eta^{-3}).
                                                                    \tag{2}
 \end{gathered}
$$
取以站点为中心、质量至少 $\delta$ 的最小最大范数半径 $r$，则 $r\ge1$。其二倍盒质量至多 $C_0\delta\le1/2$，因可用定数个半径严格小于 $r$ 的盒覆盖（对小 $r$ 直接用单站）。在半径 $r$ 与 $2r$ 之间取 $\lfloor \eta^{-1}\rfloor$ 个等宽环，内开外闭，选最轻的一道作 $D$，内侧为 $A$、外侧为 $B$。两侧几何距离至少 $\eta r$。将 $A$ 切成 $O(\eta^{-3})$ 个边长至多 $\eta r/4$ 的小盒或单站。逐片更换内侧图样，固定其余内侧站，比较 $B$ 在两份内侧条件下的概率之比。由上引任意实场分离比，每片比值至多固定常数。因为 $B$ 在该片的固定倍远处，可以是完整外部的任一子记录。若片为单站且距离为有界格数，也可用有限能量。乘后再对分母的内侧图样平均得 (2)。

## 矩的归纳

先对任一固定正整数 $p$ 证明标准化 $p$ 阶矩统一有界。$p\le2$ 已知。对 $p>2$，已知较低次矩时，按站数归纳，设所有较小表的标准化 $p$ 阶范数上盖为待定的 $M$。归纳仅缩小**权的支撑**，不改动所读的模型。大原子情形得上盖 $C_H+M\sqrt{1-\delta}$。其它情形用 (2)，得
$$
  E|X_A+X_B|^p\le M^p[\mu(A)^{p/2}+\mu(B)^{p/2}]+C_{p,\eta}.
$$
异块混合项只需较低次矩及 (2)。方括号一致小于一。$\|X_D\|_p\le M\sqrt{C\eta}$。先取 $\eta$ 足够小，再选 $M$ 足够大，三角不等式完成归纳。

改证对所有正整数 $p$ 的统一上盖
$$
        M_p=C_*\sqrt p\,\exp(-p^{-\gamma}),\qquad \gamma=1/16.    \tag{3}
$$
只需证明大于某个固定 $p_*$ 的步，小阶由上段选 $C_*\ge1$。仍对 $p$、再对站数作归纳。大原子情形对足够大的 $p$ 直接吸收。否则取 $\eta=p^{-1/4}$，置 $a=\mu(A)$、$b=\mu(B)$。按 (2) 与 (3)，混合项 $1\le k<p$ 除以 $M_p^p$ 后有上盖
$$
 \begin{aligned}
 \binom pk \frac{E |X_A|^k |X_B|^{p-k}}{M_p^p}
 &\le \exp\left\{ C p^{3/4}
       -\tfrac p2\left[x\log\tfrac{x}a+(1-x)\log\tfrac{1-x}b\right]\right.\\
 &\hspace{21mm}\left. -p^{1-\gamma}
       [x^{1-\gamma}+(1-x)^{1-\gamma}-1]\right\},\qquad x=k/p .
 \end{aligned}                                                       \tag{4}
$$
这里用 $\binom pk\le x^{-k}(1-x)^{-(p-k)}$。第一方括号非负，因为 $a+b\le1$，且在 $x\notin [\delta/2,1-\delta/2]$ 时一致正。后一方括号非负，且在该闭区间上一致正。故每项至多 $\exp(-c p^{1-\gamma})$。两个纯项直接用小表归纳，分别至多 $a^{p/2},b^{p/2}$。因此对足够大的 $p$，
$$
   \|X_A+X_B\|_p\le M_p e^{-c' p^{-\gamma}},\qquad
   \|X_D\|_p\le C M_p p^{-1/8}.
$$
相加不超过 $M_p$，完成 (3)。上调至相邻整数给全部实阶。对两份独立样本的差用 (3) 展开偶次幂，再用 Jensen 恢复单份中心化的矩母函数，得到 (1)。

## 有界变化的读数和末站

令 $U=(S+F)/2,W=(S-F)/2$，两者递增。给变量加圆圈表示中心化。由 FKG 和 Jensen，对实 $u$，
$$
 E e^{u F^\circ}\le E e^{u U^\circ} E e^{-u W^\circ}
                   \le E e^{u S^\circ} E e^{-u S^\circ}.
$$
第一步两项单调方向相反。第二步在各自乘积中补上同向的另一项，其期望至少一。由尾积分得 (1) 的范数形式。

应用于[可闭性稿 (5)](closure.md)，沿用该稿的记号。在 $\mathcal F_t$ 给定的当前记录下，有
$$
  E_{\mathbb Q}[|\widetilde Z_R(h)-m_t(h)|^2\mid\mathcal F_t]
                                        \le C_h\chi_t.              \tag{5}
$$
确实其后验两枚四次矩都由 (1) 上盖为 $C_h\chi_t^2$，同一吸收交叉项证明即得。代[位置稿 (7)](marker.md)的 $\gamma=1$，故可闭性稿 (2) 的 $p_0/24$ 可提升为 $p_0/4$。这仍未给出标记位置收敛的指数速度。
