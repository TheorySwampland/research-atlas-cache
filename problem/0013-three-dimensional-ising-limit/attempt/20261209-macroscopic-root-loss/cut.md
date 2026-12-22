# 在同一份三电流报告上除回壳占站数

下面给一般两点历程保留一个可直接测量的有限尺度量。取有限零场自由铁磁图、非负磁窗 $Y=\sum_a f_a\sigma_a$，沿用 $F_x,V,Q_C$，取 $V>0$、$F_x>0$。固定 $x$ 和站集 $S$，$N=|C_x\cap S|$。对每个 $z\in S$ 且 $G(x,z)>0$，取两份独立 $xz$ 源流 $n_1,n_2$，令 $C$ 是二者并图中的 $x$ 分量，含 $z$。零磁腿的项记零。按 $f_af_bG(a,b)/V$ 另选两端，抽独立的 $ab$ 源流 $n_3$。定义事件 $L$ 为 $a,b$ 在 $(n_1+n_3)|_{H-C}$ 中失连，有端被删时记为失连。端点重合时保留其物理标签。在这份三电流试验中 $N=|C\cap S|\ge1$。则

$$
 \nu_{x,R}(N>0)=
       \frac{V}{F_x^2}\sum_{z\in S}G(x,z)^2
                      E^{xz,xz;\,YY}\!\left[\frac{\mathbf1_L}{N}\right].
                                                                    \tag{16}
$$

给定 $z$，普通双无源在 $z\in C_x$ 时的总整数律等于两份 $xz$ 源的总整数律，这一步乘 $G(x,z)^2$。再给定两源的完整根报告，$n_1$ 在 $H-C$ 是独立无源电流。对确定 $D=H-C$，在 $H$ 抽 $ab$ 源，在 $D$ 抽无源。在共有域 $D$ 的连接事件上交换 $ab$ 源，得到 $G_D(a,b)/G_H(a,b)$ 恰为两端在限制到 $D$ 的并图中接通的概率。故条件于根报告，$E[\mathbf1_L\mid C]=Q_C/V$。最后在原报告上把 $\mathbf1_{\{N>0\}}=\sum_{z\in S}\mathbf1_{\{z\in C_x\}}/N$ 相加，证明 (16)。$S=I_s(x)$ 时左侧是原半径的准确达到率。取原锚权 $F_x/V$ 即得所问量。固定 $R,s$ 后自由耗尽。几乎处处有限的完整根可先截断，有界的指标与 $1/N$ 可传递极限。[普通双标换源](https://github.com/TheorySwampland/ising-model-cache/blob/f2ad6bc3c4da78e52912d03c46b9c3ae177b2025/research/critical-3d-ising-yang-mills-transfer/work/magnetic-projection-saturation.md) · [异域换源引理 2.2](https://arxiv.org/pdf/1311.1937#page=13)

举例说，对固定小 $s/R=\epsilon$，在右端先按 $G(x,z)^2$ 抽 $z$，总质量 $K_S=\sum_{z\in S}G(x,z)^2\asymp_\epsilon J_R$。写 $L$ 为该三电流试验的失连事件。取掉 $1/N$ 的右端恰为 $E_{\nu_{x,R}}N$。于是

$$
 \nu_{x,R}(\rho_x\ge s)
   =\frac{E_{\nu_{x,R}}N}{u_R}\,
      E\left[\left.\frac{u_R}{N}\right|L\right] .                   \tag{17}
$$

若能在任意振荡分支上证明右侧第二因子有统一正下界，一访所给的 $cJ_R/B_R$ 就能无损传给固定比例的根概率。达到原问题的正常数还同时取决于真实一访的大小。在 (4)、(11) 两类历史上，(12) 的上下矩表明 (17) 右侧两因子分别为 $\asymp_\epsilon J_R/B_R$ 和 $\asymp_\epsilon1$。这给出对同一份三电流报告的检验，分母含有整枚真实分量的重复壳站数。

一个容易误用的去标步骤是先用壳钟删掉别的分量 $U$，再把 $Q_C(H-U)$ 当作 $Q_C(H)$ 的下界。取两条仅端点相同的支路 $a-w-b$ 和 $a-v-b$，各支路两枚 $\tanh J$ 的乘积为 $p,t\in(0,1)$，固定 $C=\{w\}$。两条串联支路并联给 $G_H(a,b)=(p+t)/(1+pt)$。同一删孔在 $H$ 和 $H-\{v\}$ 对这对端点的损失分别为 $p(1-t^2)/(1+pt)$ 和 $p$。取 $Y=\sigma_a+\sigma_b$ 时两损都乘二。这个有限自由图说明，先删其它簇后得到的磁损可能更大。式 (16) 把须定价的失连和除数都留在原宿主上。

随附脚本在嵌入立方格的方环加一枚叶站上独立枚举自旋和电流，检查原根归一和 (16)。所有边的 $e^J$ 取有理数，按零、正偶、奇精确合并所有整数重数。[精确核验脚本](check.py)

在本目录运行以下命令可复算。

~~~sh
uv run --no-project check.py
~~~
