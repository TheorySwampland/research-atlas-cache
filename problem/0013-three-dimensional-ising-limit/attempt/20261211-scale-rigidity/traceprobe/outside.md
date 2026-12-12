# 时间轴有限宽下，静止零行的稠密与不稠密

取任一实际切线，保留[洛伦兹角矩](turn.md)、[质量奇次项](odd.md)、12 [球面提取 (1)–(4)][sphere]和[单向稠密 (1)][sharp]、[光锥边界 (1)–(6)](../sphere/indicator.md)的候选输入。$J$ 是内部单磁嵌入，$M,\Lambda,S$ 分别是全内部空间的质量、真实长度和静止自旋。沿用 02 [零行判据 (1)–(9)][threshold]的记号
$$
      \mathcal U_r=
      \{\text{翻号奇}\}\cap\mathbf1_{\Lambda\le r}\mathcal K
                         \cap\mathbf1_{S=0}\mathcal K .
$$
只使用该真正交，不把两次锐谱投影的像当作真交。

## 条件

假设
$$
  \boxed{\quad
    \forall\lambda>0\quad\exists\,R_\lambda<\infty,\qquad
              (1-E_{R_\lambda}^{S_X})\Pi_t P_\lambda=0 .
       \quad}                                                       \tag{1}
$$
$P_\lambda$ 为全方向抛物线荷的共同低谱投影，$E^{S_X}$ 为[时间轴稿](tiny.md)用二点谱权 $S_X$ 定义的 Hankel 带投影。这里只在本页用 $R_\lambda$ 记宽度，允许任意依赖门槛。不需沿伸缩轨道取共同常数。也可以只要求每个 $v\in\mathscr B$ 各有自己的时间轴有限带。事实上在固定 $\mathcal B_\lambda$ 中，一列整数宽度给出的闭线性子空间若已穷尽，由 Baire 定理其中一枚是全空间。

在 (1) 下有
$$
  \boxed{\quad
  X\text{ 整场伸缩固定}
       \quad\Longleftrightarrow\quad
  \text{存在 } r>0 \text{ 使 }
                 \overline{J^*\mathcal U_r}\ne L^2(d\rho_X).
       \quad}                                                       \tag{2}
$$
因而只需一枚非零的纯磁内波正交于短段的零行真交，不必正交于整份短长度带。若已知单磁约化每根光荷，则约化长度，(2) 的右边自动成立。确实正长度上有非零磁向量，可取它的一个非零长段。反过来在固定点，[单磁反演 (4)](inversion.md)与[时间轴识别](test.md)给 (1)，且 t16w [双向交织][fixed]给 (2) 右边。下面证明充分性。

## 球面读数是单变量整函数

[任意有限谱宽](width.md)先给 $K(r)=r^{-2d}$，$1/2<d<3/4$，特别 $d\rho_X$ 是常数乘 $m^{2d-2}dm$。任取普通角零的翻号奇向量 $v\in\mathcal B_\lambda$。用 (1) 的一个严格较大门槛，由[角矩稿 (7)](turn.md)与[奇次稿 (5)](odd.md)得到
$$
       \Pi_\sigma v(m,E)=\sum_{k\ge0} E^k p_k(m/E),
       \qquad \deg p_k\le k,\qquad
       \|p_k\|_{L^2((0,1),u^{2d-2}du)}
                                  \le C_v C_\lambda^k/(k!)^2 .
$$
这里在正质量上，每个 $p_k$ 都只有实变量 $u=m/E$。由普通区间上的 Legendre 展开，$p_k$ 的各单项式系数也有同式上盖，放大 $C_\lambda$ 即可。确实权有正下盖，平移到 $[-1,1]$ 后每阶 Legendre 系数至多多付 $C\sqrt{k+1}$，而各阶单项式系数绝对和至多指数增长。因此上述级数是 $m,E$ 的二元整函数 $F(m,E)$，模至多 $C_v e^{C_\lambda\sqrt{|m|+|E|}}$。逐质量它与 12 [球面稿][sphere]中静止零行的单磁分量在 $E>m$ 上相同，故在全部复 $E$ 上相同。

任取整数 $p\ge0$。按 12 的 $T_{0,p}$，有
$$
     h(m)=m^p\int_{-1}^1 t^p F(m,mt)\,\frac{dt}{2},
             \qquad
     \chi(m)h(m)=\big(J^*\chi(M)T_{0,p}v\big)(m) .                         \tag{3}
$$
$\chi$ 为任意偶 Gevrey 频率窗的 Fourier 变换，衰减指数严格大于 $1/2$。$h$ 是整函数，增长至多 $C_{v,p}e^{C_{\lambda,p}\sqrt{|m|}}$。

## 一枚正交波排除全部奇次

按 (2) 取 $u=Jg\ne0$，$u\perp\mathcal U_r$。把 (3) 分解为 $h=h_e+m h_o$，$h_e,h_o$ 均为偶整函数，仍有上述平方根增长。选择非零实偶 $\chi$ 的 Fourier 支紧含于 $(-r/3,r/3)$。令
$$
       v_o=J(\chi h_o),\qquad
       v_e=J(\chi h_e),\qquad y=\chi(M)T_{0,p}v .
$$
由 12 [球面提取 (3)][sphere]有 $y\in\mathcal U_{r/3}$。另一方面，$\chi h_e,\chi h_o$ 都是同一带内的偶 Schwartz 函数，按[精确支撑稿 (2) 之前](recover.md)的 Gevrey 移线即可，不需要该稿的局部偶解析前提。因此由 t16w [磁余弦支撑 (2)][mass]，$v_o,v_e$ 也在 $\mathcal U_{r/3}$。注意未假定 $M v_o$ 为短长度。已知的是
$$
                        J^*(y-v_e)=J^*M v_o .
$$

对 $|t|<r/2$，真实质量余弦将上述三个向量都送入 $\mathcal U_r$，因为它保静止自旋且长度速度一。单磁投影约化质量，$u$ 在单磁列，所以
$$
 \langle u,\cos(tM)v_o\rangle
    =\langle u,\cos(tM)M v_o\rangle=0 .
$$
第二项先用 $y-v_e$ 配对。仿照 02 [源的反局域性 (1)][source]，积分后得 $\langle u,e^{itM}v_o\rangle=0$。由正能量，该函数在上半平面有界全纯并连续至实轴，故恒零。Fourier 唯一性给 $\bar g\,\chi h_o=0$ 于 $d\rho_X$ 几乎处处。$g$ 非零且测度无原子，故整函数 $h_o=0$。

因此 (3) 对每枚 $p$ 都是偶函数。写 $p_k(u)=\sum_{j\le k}c_{kj}u^j$，固定 $k$，取 $0\le p<k$ 且 $p+k$ 为奇数。由 $[m^{p+k}]h=0$ 得
$$
       \int_{-1}^1 t^p
                 \sum_{\substack{j\le k\\j\text{ 奇}}}
                        c_{kj}\,t^{k-j}\,dt=0.
$$
这些 $p$ 恰好遍历和式中可能的次数，故所有奇次 $c_{kj}$ 为零。由[奇次稿 (6)](odd.md)有
$$
          \mathbf1_{E>R_{\lambda'}}\mathsf I\Pi_\sigma P_\lambda=0
                                             \quad(\lambda'>\lambda).
                                                                    \tag{4}
$$

## 从任意宽度回到两倍门槛

任取 $v\in\mathcal B_\lambda$，$u=\Pi_\sigma v$。由 (4) 和[单磁反演 (1)](inversion.md)，$u\in\mathscr B$。按[短长度稿末段](germ.md#单磁投影的真菱形图)与 t16x 全角反向波的相容性，此时 $u^\natural=\Pi_\sigma v^\natural$，所以由[光锥边界 (3)](../sphere/indicator.md)有
$$
          e^{-2\sqrt{L E}}u^\natural\in\mathcal H_\sigma
                                           \qquad(L>2\lambda).
$$
在这一相容性中只用两波均在 $\mathscr B$，因为逐质量静止零自旋行上的整延拓和内部反射保持单磁投影。也可先由[光锥边界 (1)](../sphere/indicator.md)推出 $u\in\mathcal B_\lambda$，再直接应用上述全能量上盖。

还需在单磁**比较盘图**使用这份反向波。由 (4) 和[角矩稿 (7)–(8)](turn.md)，$u$ 的 $E^k$ 系数是次数至多 $k$ 的速度多项式。在一个固定内接小正方形上，角测度有正下盖。对每个多项式用两份 Legendre 展开，单项式系数上盖只比角二次范数多 $C^{k+1}$。按 (7) 可将 $u$ 写成物理变量 $E,\mathbf p$ 的齐次多项式级数，在正反两锥上的绝对和至多 $C_{v,\lambda} e^{C_\lambda\sqrt E}$。故乘任意紧含半径 $s$ 时间区间、衰减指数大于 $1/2$ 的 Gevrey 窗时，可逐项用磁窗的时空导数，如[短长度稿 (6)](germ.md)。这给比较盘及真实盘的同一图关系，在第二槽由真实图唯一性即为 $\overline{\widehat f(-E)}u^\natural$。

照[光锥边界 (4)](../sphere/indicator.md)在比较盘图使用[临界时间窗](../sphere/window.md)。任取 $A>2\lambda$，先选 $2\lambda<L<\tau A<A$，得到
$$
       \left(\widehat f_s(E)u,\
            e^{-\pi A/(2s)}\overline{\widehat f_s(-E)}u^\natural\right)
                                \longrightarrow (u,0).
$$
比较盘第一块在门槛 $A$ 强趋于 $\mathsf I\mathbf1_{E\le A}\mathsf I$，见[单磁反演](inversion.md)。故 $\mathsf I u$ 的能量不超过 $A$。降 $A$ 得
$$
        \boxed{\qquad
         \mathbf1_{E>2\lambda}\mathsf I\Pi_\sigma P_\lambda=0.
               \qquad}                                              \tag{5}
$$
由[类时相位 (1)–(7)](phase.md)以及该稿所引 02 的两层提升与支撑法向传播，即得这枚实际切线的整场伸缩固定，证 (2)。这一步不要求原来的 $R_\lambda$ 随 $\lambda$ 线性增长。

当 (1) 和 (2) 右边在每条实际切线上成立时，同稿的消漂移与题面格距归约给完整 C。实际的逐门槛有限宽和某段不稠密仍待证。

[threshold]: ../../20261211-ising-c4-02-entropy/origin/threshold.md
[sphere]: ../../20261212-ising-12-scale-flow/legendre.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
[source]: ../../20261211-ising-c4-02-entropy/front/source.md
