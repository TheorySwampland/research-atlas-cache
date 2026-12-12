# 第一支的负频可达空间

Lacia，ising-max-02。固定[点值 (1)–(5)](evaluation.md)、[高角 (1)–(5)](tangent.md)（57aa306e）的实际磁切线、增广网与候选前提，另用[共同偏移 (1)–(6)](common.md)（5bfc2a3d）与[单磁切口 (3)](../border/slit.md)。以下区分逐点单射和整份 Hardy 空间上的像稠密。仅在最后的充分条件取有限质量重数。

## 可达空间

$r$ 是有号频率，$H_\pm$ 是实轴 Fourier 的正负半轴投影。以 $\mathcal I$ 表内部正质量空间 $\mathcal K$ 对所有普通角 $m$ 的正交和。$\mathcal U$ 为第一支的上半面内函数乘法。定义
$$
 \begin{aligned}
  \mathcal A&=\overline{\mathcal U^* H_-L^2(dr;\mathcal O)}
                               \subset H_- L^2(dr;\mathcal I),\\
  \mathcal N&=H_- L^2(dr;\mathcal I)\ominus\mathcal A
        =\{h\in H_- L^2(dr;\mathcal I):\mathcal U h\in H_+L^2(dr;\mathcal O)\}.
 \end{aligned}
$$
则
$$
 \boxed{\begin{aligned}
  \mathcal A
    &=\overline{\operatorname{span}}\{
        e^{-isr} h_v(r): v\in\mathbf1_{L\le s}\mathcal H,\ s>0\},\\
  H_-L^2(dr;\mathcal I_{\rm mag}) &\subset \mathcal A,\qquad
     \mathcal A\text{ 约化 }M\text{ 及普通角}.
 \end{aligned}}                                                       \tag{1}
$$
$L=2\sqrt P$，$h_v$ 是[复点稿 (2)](evaluation.md)的整条第一支输入，$\mathcal I_{\rm mag}$ 是静止自旋零的全部单磁列。这里约化质量**不含**先对静止自旋 $S$ 逐行投影的结论。

由共同偏移 (1)，在四支闭像上 $H_-$ 被 $e^{-isr} k_v(r)$ 闭张成，其中 $k_v$ 为合并的四支输出，$v$ 与 $s$ 如上。投回第一支即得首行。由单磁切口 (3)，对每个普通角、每枚允许的平坦窗 $f$ 和任一负频二次函数 $p$，$p(r) k^-_{\ell,f}(r)$ 仍在 $H_-$，而第一支的转置取值为 $p(r) f(M)$。平坦窗稠密，得单磁包含。

对一般生成元及固定平坦窗 $f$，用高角稿 (3) 之前的变参数构造，取动量次数零，不除以 $\sqrt{2r}$，得
$$
       e^{-isr}\big\{U(r) f(M) h_v(r)
             + f(-M+i0\operatorname{sgn}r)\text{ 作用后的第二支}\big\}
                  \in H_- L^2(dr;\mathcal O) .
$$
第二支内质量乘子放在 $V(r)$ **以前**，初始振幅与 $k_v$ 相同。这里的支撑先对普通角有限波作，零次时两支上盖都是 $\sup|f|$ 乘原二次范数，故可用普通角截断扩充。于是 $\mathcal A$ 对 $f(M)$ 不变。正实轴上实的窗 $f(M)=\exp(-c M^{1/4}-M^{-1/4})$ 取 $c=1,2$ 即分离所有正质量，因为二者的比为严格单调函数。这两枚有界自伴乘子给质量谱约化。普通角用实转动交织。$\mathcal A$ 还对任意有界下半面 Hardy 乘子不变，由定义及 $\mathcal U^*$ 是乘法即知。

## 单个质量的移行

将 $\mathcal A$ 按 $(M,m)$ 分解成 $\mathcal A_m(M)$，包含在 $H^2_-(\mathcal K(M))$ 中。以下在各个正质量的实际底测度下读。置
$$
    a=\sqrt{2M},\qquad b_a(r)=\frac{r+ia}{r-ia},\qquad
          P_m(M)=\mathbf1_{\{S+m\ge0\}} .
$$
有
$$
 \boxed{\begin{aligned}
       &(P_m+b_a(1-P_m))\mathcal A_m(M)
                       \subset \mathcal A_{m+1}(M),\\
       &(b_a P_m+1-P_m)\mathcal A_{m+1}(M)
                       \subset \mathcal A_m(M),\\
       &\overline{\{g(-ia):g\in\mathcal A_m(M)\}}=\mathcal K(M).
 \end{aligned}}                                                       \tag{2}
$$
均对几乎每个 $M$、全部整数 $m$ 成立。

前两式用乘 $p_1\mp i p_2$ 后再在第一支除去 $r(r-ia)$。具体取支在 $L\le s$ 的物理向量，先以 $\chi(\epsilon\sqrt E)$ 磨光，$\chi$ 是偶 Schwartz 窗、频宽一、$\chi(0)=1$。谱费至多 $\epsilon$，普通范数趋于原向量；此后可乘物理动量，且不再增加上端。两次操作后取 (1) 及门槛 $s+\epsilon$。在质量正紧段用 $(r-i\delta)^{-1}(r-ia)^{-1}$ 作用于 $\mathcal A$，这一步可由质量截断及有界下半面乘子用阶梯逼近。实边所剩是 $r/(r-i\delta)$ 乘 (2) 的相应系数，因增大 $|j+m|$ 的一步系数为 $r-ia$，反向为 $r+ia$。送 $\delta,\epsilon\downarrow0$，整个移行收缩，得闭空间包含。按质量直接积分拆回即可。

末式需允许评价点随质量变化。证明同点值稿 (5) 的分离法，不能从每个固定 $a$ 的几乎处处结论直接代入。若不稠密，则在一份正紧质量带上有非零二次截面 $u(M)$ 逐质量与所有评价正交。可测性可用 $\mathcal A_m$ 的可数稠密表及评价的局部一致有界性。对 (1) 中每个 Poincaré 光滑生成元及其可数个李代数字同取满测集。按点值稿 (2) 的逐质量解析代表，去掉 $e^{-as}$ 因子即可读 $h_v(-ia)$。再用 $MS$ 的任意幂，点值稿 (3) 的阶乘上盖允许按 $j$ 隔离。此时恰为 $E_*=-M$，用点值稿 (4) 之后的第二种归纳得到对每个 $j$ 和原壳所有 $E$ 的正交。普通空间稠密性给 $u=0$，矛盾。

## 一项有限重数结论

令 $P_{\rm fin}$ 是内部质量谱中 $\dim\mathcal K(M)<\infty$ 的集合的投影。则
$$
      \boxed{\qquad P_{\rm fin}\mathcal N=0.\qquad}                 \tag{3}
$$
这是按实际质量可测集合的结论，允许所取维数不一致。并未假设全部内部质量重数有限。

固定 (2) 成立且 $\dim\mathcal K(M)=d<\infty$ 的正质量。每份 $\mathcal A_m(M)$ 对 $b_a$ 不变，且 $b_a$ 是正半轴 Hardy 平移的圆盘坐标（在此取下半面）。有
$$
       \dim(\mathcal A_m(M)\ominus b_a\mathcal A_m(M))=d,
$$
并且 $-ia$ 上的评价在这一差空间单射。确实差空间正交于所有严格正次移位。取任一有限正交规范系，它们的逐点内积除常权后在圆周上的所有非零 Fourier 系数为零。具体在 $b_a$ 的圆周坐标下，先将各函数除以 $\sqrt{a/\pi}/(r-ia)$ 以换到圆周概率测度。故这些向量逐点仍正交规范，个数至多 $d$。另一方面 $b_a$ 在 $-ia$ 为零，评价因 (2) 从差空间满射到 $d$ 维，强制维数等号及单射。

取 $m_0$ 使 $P_m=1$ 于 $m\ge m_0$，因有限维只出现有限个静止角。由 (2)，
$$
        b_a\mathcal A_{m+1}\subset\mathcal A_m\subset\mathcal A_{m+1}.
$$
末个空间中在 $-ia$ 消失的向量恰是首个空间，两较大空间在此点均满评价。故三者中后两者相等，所有 $m\ge m_0$ 稳定。将这些等号拆回到 $P_m=1$ 对所有 $m\ge m_0$ 的有限重数质量集上。若稳定空间仍非整个负频空间，则存在该集上的非零 $h$，对每个 $m\ge m_0$ 都有 $U_m h\in H_+$。这与[高角 (1)](tangent.md)及实边等距矛盾。按可数的 $m_0$ 穷尽，得几乎每个上述质量上在高端已为全空间。

由 (2) 次式，若 $\mathcal A_{m+1}$ 为全空间，则 $\mathcal A_m$ 至少包含 $b_a H^2_-$。在 $-ia$ 的满评价再给 $\mathcal A_m=H^2_-$，因为 Hardy 函数在内点消失恰等价于可除该内因子，可直接换圆盘坐标。向下归纳得 (3)。一般无限重数时，差空间的评价有稠密像未必单射，且静止角未必有上界，不可沿用此计数。

**限制。** (1)、(3) 研究的是第一支在负频空间上的转置闭像。它和 [整锥行 (2)](row.md) 中的实边核不同。后者还量到原始第二支超过整锥标准部分的空间。
