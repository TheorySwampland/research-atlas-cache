# 楔对偶与双槽交织对全局奇异部分的限制

ising-07，Lacia。固定一枚实际切线，记其真空 Hilbert 空间为 $\mathcal H$，以 $M(W)$ 表真空楔代数，$W'$ 表几何对楔。沿用[支撑稿 (1)–(6)](support.md)全部候选前提，尤其是逐切线的代数半侧模包含及[楔对偶](../../20261211-ising-kac-fold/modular/wedge.md)。本页只讨论该稿中的 $\mathcal T_1$，用 $\pi$ 表局域列代数的限制。固定 $W$ 后的内外方位可任取。

## 结论

设 $\mathcal S\subset\mathcal T_1$ 为非零闭约化子空间，约化 $\mathfrak B|_{\mathcal T_1}$，且落在全局真空表示的奇异部分。则在 $\mathcal S$ 上每一楔都有忠实正规表示
$$
      N=\pi(M(W))\subset \widehat N=\pi(M(W'))' .
$$
对任一单位 $\xi\in\mathcal S$，令 $\xi_\ell$ 是向 $W'$ 一侧作空间平移距离 $\ell$ 所得。存在 $\widehat N$ 中的网 $0\le F_\lambda\le1$，使
$$
 \boxed{\qquad
    F_\lambda \longrightarrow 1\ \text{强收敛},\qquad
    \lim_{\ell\to\infty}\omega_{\xi_\ell}(F_\lambda)=0
                          \quad\text{对每个固定 }\lambda .
             \qquad}                                                 \tag{1}
$$
这族 $F_\lambda$ 不依赖 $\xi$。但在 $N$ 上有
$$
              \|\omega_{\xi_\ell}\circ\pi-\omega_\Omega\|_{M(W)_*}
                         \longrightarrow0 .                         \tag{2}
$$
因此 $\widehat N\ne N$。更一般地，不存在正常数 $d$ 和正规条件期望 $E:\widehat N\to N$ 使
$$
                   E(X)\ge dX\qquad (0\le X\in\widehat N).          \tag{3}
$$
特别地，若额外知道奇异部分中每个非零约化子空间内都能找出非零约化部分，在那一部分上有任一楔的对偶性或 (3)，则 $\mathcal T_1$ 的奇异部分为零。此页不假定局部正规性本身就给出上述性质。

## 常值楔算子

由[内部群实现 (7)](internal.md)，$\mathcal S$ 约化物理群。固定 $X\in M(W')$，在完整 Hilbert 超积上作常值作用。对任一 $\eta\in\mathcal S$ 和 $\epsilon>0$，由 $s(M(W))\eta=\eta$，有 $A_j\in M(W)$，$\sup_j\|A_j\|\le K_\epsilon$，使 $[A_j\Omega]$ 在 $\eta$ 的 $\epsilon$ 内。若 $X_\alpha\to X$ 强星且一致有界，则
$$
      \|[X_\alpha-X]\eta\|
        \le \epsilon\sup_\alpha\|X_\alpha-X\|
                      +K_\epsilon\|(X_\alpha-X)\Omega\| .
$$
括号表示常值作用。故 $X$ 的作用是有限有界区域内的局域元作用在 $\mathcal S$ 上的强极限。这里在楔内取小区域生成的代数，再作强星逼近。可先取平移小卷积以保证各常值列保持能量紧性。于是 $\mathcal S$ 约化常值 $M(W')$，且表示正规。所有楔同理。结合物理平移和[远对楔 (2)](support.md#远对楔上盖)得本页 (2)。$X\ge0$ 在核中时，(2) 给 $\omega_\Omega(X)=0$，真空对楔分离，故表示忠实。这一论证没有把整枚截锥的扩大交换子代数预先当成由有界局域元生成。

## 两个独立列指标

在 $W'$ 内取一枚向未来的截锥 $C$，参数 $c>0$，按与 $W$ 相反的空间轴使用[半侧式 (5)](support.md#应用于楔与截锥)。令 $B_j\in M(C)$，$\|B_j\|\le K_B$，且 $B_j\Omega$ 沿超滤子弱趋零。向 $W'$ 侧作空间平移距离 $\ell$ 后的算子记为 $B_{j,\ell}$。另任取 $A_j\in M(W)$，$\|A_j\|\le K_A$。在原 Hilbert 空间取弱极限
$$
                   h_\ell=\mathrm{w}\!-\!\lim_{\mathcal U}
                                      A_j^*B_{j,\ell}\Omega .
$$
有
$$
            \boxed{\quad
                \|h_\ell\|^2
                    \le C K_A^2 K_B^2(1+c\ell)^{-1/4}.
                        \quad}                                      \tag{4}
$$
确实，弱极限向量的范数平方等于两次独立弱极限所得的配对。由两个区域的类空交换，
$$
  \|h_\ell\|^2
       =\lim_{j\to\mathcal U}\lim_{k\to\mathcal U}
                \omega_\Omega\!\big((A_j A_k^*)
                                  (B_{j,\ell}^* B_{k,\ell})\big).
$$
对每对 $j,k$，把两个因子各分成两枚自伴元，用[支撑稿 (6)](support.md#远对楔上盖)估计真空协方差。对楔平移的约定可用共同平移换成截锥外移。真空边际乘积在先取 $k$ 极限时消失，因 $\omega_\Omega(B_{j,\ell}^* B_{k,\ell})\to0$，另一因子有界。得 (4)。这一步不需强收敛 $A_j^* B_{j,\ell}\Omega$，也不需两区域的代数分裂。

## 双槽交织

设 $V:\mathcal H\to\mathcal S$ 有界，且
$$
                    V X=\pi(X)V\qquad(X\in M(W')) .                \tag{5}
$$
记物理推进为 $U(s)$，令 $f_\delta$ 为宽度 $\delta>0$ 的实 Gaussian 概率密度，
$$
        V_\delta=\int f_\delta(s)
                 U_{\mathcal S}(s) V U_{\mathcal H}(-s)\,ds .
$$
则 $V_\delta$ 仍满足 (5)，且 $V_\delta\to V$ 强星。将证明
$$
             \boxed{\qquad \lim_{\ell\to\infty}
                       \|V_\delta^*\xi_\ell\|=0
                        \qquad(\delta>0\text{ 固定}).\qquad}        \tag{6}
$$

先用 $s(M(W))$ 取 $A_j^{(r)}\in M(W)$，$[A_j^{(r)}\Omega]\to V\Omega$，每一固定 $r$ 有一致算子界，可随 $r$ 增大。对各列按同一 $f_\delta$ 作模共轭卷积，记所得为 $L_j^{(r)}$。则
$$
       [L_j^{(r)}\Omega]\longrightarrow V_\delta\Omega,\qquad
       [L_j^{(r)*}\Omega]\longrightarrow h\quad
                                     \text{在完整 Hilbert 超积中}.   \tag{7}
$$
第一式因 $V\Omega$ 的原列推进连续模保证原列卷积与极限空间强积分相同，可用紧区 Riemann 和再去 Gaussian 尾。第二式由 Tomita 关系。具体在第一式的磨光以前，算子 $A_j^{(r)}\mapsto L_j^{(r)*}\Omega$ 是 $A_j^{(r)}\Omega$ 先作 $e^{-\pi B}\widehat f_\delta(B)$ 再作模共轭，$B$ 为推进生成元，Gaussian 使该乘子有界。因此第二列为 Cauchy 列。不要求 $h$ 本身在 $\mathcal S$ 内。

对任一 $\chi=X\Omega,\ X\in M(W')$，由 (5) 与原列交换，
$$
                [L_j^{(r)}\chi]\longrightarrow V_\delta\chi .
$$
先取上一节的 $B_j$，令 $\zeta_\ell=[B_{j,\ell}\Omega]$，不要求它属于 $\mathcal S$。上式给
$$
 \begin{aligned}
    \langle V_\delta\chi,\zeta_\ell\rangle
        &=\lim_r\lim_{j\to\mathcal U}
                      \langle \chi,B_{j,\ell} L_j^{(r)*}\Omega\rangle\\
        &=\langle [\chi],[B_{j,\ell}] h\rangle .
 \end{aligned}
$$
最后一个配对把 $h$ 换回 $[L_j^{(r)*}\Omega]$ 的费用至多
$K_B\|\chi\|\|h-[L_j^{(r)*}\Omega]\|$，故与 $\ell$ 无关，且不付 $X$ 的算子范数。先固定 $r$，由 (4) 得这份替换后的泛函在 $\|\chi\|\le1$ 上随 $\ell\to\infty$ 一致趋零。再放 $r$，由 $M(W')\Omega$ 稠密，得 $\|V_\delta^*P_\mathcal S\zeta_\ell\|\to0$。

最后任取 $\xi\in\mathcal S$，用 $s(M(C))\xi=\xi$ 取有界 $B_j\Omega$ 逼近到任意精度。$\xi$ 与常值真空副本正交，故可在 $M(C)$ 中减去 $B_j$ 的弱算子超极限。逼近误差不增加，因为在向量上正是扣去常值正交投影。所得 $B_j\Omega$ 沿超滤子弱趋零，且平移后的误差与 $\ell$ 无关。由 $\|V_\delta\|\le\|V\|$ 得 (6)。

## 从交织族到单位

取一族满足 (5) 的部分等距 $V_i$，值域两两正交且闭张成 $\mathcal S$。可直接用极大族证明存在。若补投影 $P\ne0$，它与 $\pi(M(W'))$ 交换。取非零 $\eta\in P\mathcal S$，按 $s(M(W))\eta=\eta$ 选一致有界 $A_j\in M(W)$ 使 $P P_\mathcal S[A_j\Omega]\ne0$。于是
$$
                  \chi\longmapsto P P_\mathcal S[A_j\chi]
$$
给非零有界交织，因常值 $M(W')$ 约化 $\mathcal S$。取其极分解的部分等距仍为交织，矛盾。无须单扇区不可约性或统计维数的预设。

取有限指标集 $I$ 并取 $\delta>0$，
$$
               F_{I,\delta}=\sum_{i\in I} V_{i,\delta}V_{i,\delta}^*
                                    \ \in\widehat N .
$$
由平均的 Cauchy 不等式，
$$
        F_{I,\delta}\le \int f_\delta(s)\,
                 U_{\mathcal S}(s)
                    \Big(\sum_{i\in I}V_i V_i^*\Big)
                 U_{\mathcal S}(-s)\,ds \le1 .
$$
有限组先送 $\delta\downarrow0$，再扩大组即得 (1) 首式所需的强逼近，可按有限向量集合和精度取网。第二式对每个固定 $I,\delta$ 由 (6) 给出。

若有 (3)，则
$$
        d\,\omega_{\xi_\ell}(1-F_{I,\delta})
             \le\omega_{\xi_\ell}(E(1-F_{I,\delta})) .
$$
固定 $I,\delta$ 先送 $\ell\to\infty$，左边趋 $d$，右边按 (2) 为 $N$ 上的正规真空态作用于 $E(1-F_{I,\delta})$。沿 (1) 的强逼近，正规性使该值趋零，矛盾。证毕。

**边界。** (1) 证明的是在楔对偶的扩大代数上，远平移态族没有一致正规性。若没有 (3)，不能把 (2) 从 $N$ 传到 $\widehat N$。尤其此稿没有证明全局奇异部分不含无限指数的表示，也没有排除[支撑稿 (1)](support.md)中与各楔有界制备正交的 $\mathcal T_0$。
