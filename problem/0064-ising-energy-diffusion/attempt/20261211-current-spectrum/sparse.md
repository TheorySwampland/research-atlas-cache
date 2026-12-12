# 高频率分辨与高权重上的稀疏投影

2026-12-12 UTC。纸面定理。固定 $gh\ne0$。本篇不限制向量整体的表示，考察它在一组指定字上的平方质量。这里的稀疏度按每一跨度、每一权重分别计数。除绝对位置的特殊说明外，采用锚定字的动量空间。

## 谱投影上界

设 $H=L_k$ 或 $K_k$，后者在能量方向延拓为零。记 $M(w)$ 为 Pauli 权重，$l(w)$ 为跨度。令 $\mathcal S$ 为任一字集，$P_\mathcal S$ 为坐标投影。设所有 $w\in\mathcal S$ 满足 $M(w)\ge m\ge2$，且对每个 $M,l$，
$$
|\{w\in\mathcal S:M(w)=M,\ l(w)=l\}|\le A e^{\theta M},\qquad A\ge1,\quad\theta\ge0 .
\tag{1}
$$
则对任意长至多 $a$ 的实区间 $I$，
$$
\boxed{\displaystyle
\|P_\mathcal S \mathbf1_I(H)\|^2
\le C_a\left(\sqrt\theta+\sqrt{\frac{\log(A(m+1))}{m}}\right).}
\tag{2}
$$
常数对动量、区间中心和字集一致。$\mathcal S$ 可以无穷，跨度没有上界。若将 (1) 改成整个 $\mathcal S$ 至多 $A$ 项，则可把右边改为 $C_a\sqrt{(1+\log A)/m}$，此版也用于绝对位置空间。

证明由 [跃迁幅度](spread.md#定理) 及该稿的跨度跃迁估计，在某个固定小区间 $|t|\le t_0$ 有
$$
|\langle v,e^{itH}w\rangle|
\le C\exp\left(-ct^2\max(M(w),M(v))-|l(w)-l(v)|\right).
\tag{3}
$$
两条估计取几何平均即可。对 $t^2\ge2\theta/c$，先按跨度再按权重对绝对行和及列和求和，由 Schur 估计得
$$
\|P_\mathcal S e^{itH}P_\mathcal S\|\le
\min(1,C A |t|^{-2} e^{-ct^2 m/2}).
$$
取 $r^2=C'(\theta+\log(A(m+1))/m)$。常数 $C'$ 充分大时，在 $r\le|t|\le t_0$ 上该上界为 $O(1/m)$。取非负带限函数上盖 $\mathbf1_I$，其 Fourier 变换支撑在 $[-t_0,t_0]$ 且上确界为 $O_a(1)$。可以用以区间中心为原点、尺度充分宽的 sinc 平方乘常数。于是 $\|P_\mathcal S\mathbf1_I(H)P_\mathcal S\|$ 由上述算子范数的积分乘 $C_a$ 控制，得 (2)。若整个集合至多 $A$ 项，直接积分 $\min(1,C A e^{-ct^2 m})$ 即得最后一版。

## 任意窄带向量

若 $\|v\|=1$，$\|(H-\omega)v\|\le\epsilon$，则
$$
\|P_\mathcal S v\|\le \epsilon+
C\left(\theta+\frac{\log(A(m+1))}{m}\right)^{1/4}
\tag{4}
$$
由先截到 $[\omega-1,\omega+1]$ 即得。因而若 $\epsilon\to0$ 且低权重质量在每个固定上界下趋零，则对任意按权重次指数增长的规模限制，每一跨度、每一权重都选择最重的相应数目坐标，这些坐标的总质量仍趋零。具体地，对任意 $b(M)\ge1$、$\log b(M)=o(M)$，有
$$
\sup_{\mathcal S:\,|\mathcal S_{M,l}|\le b(M)}
\|P_\mathcal S v\|\longrightarrow0 ,
$$
其中 $\mathcal S_{M,l}$ 是 (1) 左侧的集合。只须先取 $m$ 大使 $M\ge m$ 时 $b(M)\le e^{\theta M}$，再令 $\theta\downarrow0$。相同推理也表明存在固定小 $\theta>0$，使任意此类归一化序列在每个跨度、权重只保留 $e^{\theta M}$ 项时至少丢失一半平方范数。

## 扩散假设下的一个二择

记 $s(k)=\|e(k)\|^2$，$B_k=iK_k|_{e^\perp}$，$j=j(k)$ 为 [题定流](source.md#可复用结论)。定义
$$
u=(\eta-B_k)^{-1}j,\qquad
o=\frac{\eta}{\eta^2+K_k^2}j,\qquad
a=-B_k(\eta^2+K_k^2)^{-1}j .
$$
$o,a$ 分别是奇和偶 $Y$，$u=o-a$。若原题成立，则沿 $\eta=k^2 z$、固定 $z>0$，
$$
\eta\|o\|^2\to\chi D/2,\qquad
\eta\|a\|^2\to\chi D/2,\qquad
\|K_k o\|^2=O(\eta).
\tag{5}
$$
确实，写 $f_k(\eta)=s(k)M(k,\eta)=\langle j,o\rangle$。有 $\eta\|o\|^2=(f_k-\eta f_k')/2$，$\eta\|a\|^2=(f_k+\eta f_k')/2$。$z\mapsto f_k(k^2 z)$ 在右半平面解析，在每个紧子集由正谱积分逐项比较有界，具体用
$$
\left|\frac{z}{z^2+x^2}\right|\le \frac{C}{1+x^2}\qquad(x\in\mathbb R).
$$
由于在正实轴上趋于常数 $\chi D$，由解析正规族及唯一性，导数在正实轴趋零。最后 $\|K_k o\|^2=\eta^2\|a\|^2$ 即得。

假设 [奇慢模判据 (3)](cluster.md#奇慢模的判据) 右侧的点谱例外都不存在。则 $v=o/\|o\|$ 为未压缩的奇慢模，因为
$$
\|L_k v\|\le\|K_k v\|+C|k|\to0 .
$$
由该判据在全部固定低权重上的质量趋零。故在原题成立时，要么某个动量上有非零频率本征向量或奇 $Y$ 零模，要么对任意 $b(M)$ 如上，真实预解向量满足
$$
\boxed{\displaystyle
\limsup_{k\to0}\ \sup_{\mathcal S:\,|\mathcal S_{M,l}|\le b(M)}
\frac{\|P_\mathcal S u\|^2}{\|u\|^2}\le\frac12 .}
\tag{6}
$$
这一步是**相对误差**结论，需要注明两个前提。没有把 (6) 当作无条件的原链扩散判据。关于不依赖这些前提的绝对误差见 [多分支下界](branch.md)。
