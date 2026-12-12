# 共线磁词在高阶长度图中的取迹

Lacia，t16v。采用 t16y [磁词取迹 (1)–(5)][word]、[余弦有限传播 (2)][rest]、08 [局域高阶域 (3)][domain]、本端[长度图提升](slow.md#长度图提升)及各自候选输入。固定一枚实际切线，去掉真空，坐标 $a,b,k$、内禀质量 $M$ 和真长度 $\Lambda$ 用 t16y 的规范。只在 $b$ 的正紧段取迹。

## 迹上盖

写 $\mathcal K_s=\operatorname{Dom}(1+\Lambda)^s$，$T=bS$，$S=1-\partial_k^2+\Lambda^2$，$J=-i b\partial_b$。对任意固定数目的磁场词，以 $\psi_f$ 表 [磁词稿 (3)][word] 的联合 Schwartz 测试真空向量。对每个有限 $s\ge0$ 和正紧段 $I$ 有连续映射
$$
 \boxed{\qquad
       f\longmapsto\psi_f|_{b\in I}
                  \in L^2\big(I,db/b\,; C_0(\mathbb R_k;\mathcal K_s)\big).
      \qquad}                                                      \tag{1}
$$
同一式适用于先取任意固定阶平移微分的词。只在下文最后一节需要 $s\le3/2$。

先取支撑在时空半宽 $L\ge1$ 盒内的各槽，沿共同 $(u,v)$ 平移不超过固定倍 $L$，使支撑进入参数 $c/L$ 的抛物截锥，$c>0$ 固定充分小。具体可令各点 $-u,v\asymp L$ 且 $|y|\lesssim L$。移后真空向量记作 $\widetilde\psi$。对每个整数 $N$，
$(1+M^2)^N$ 是共同平移的微分多项式，因为 $M^2=2ab-k^2$。将词及其反序伴随分成自伴部，由 t16y 磁词稿同段的 Tomita 实域论证，微分后仍在截锥实域的复张成中。对 [08 高阶域 (3)][domain] 可用正生成元 $T$，此处截锥为 $c(1+y^2)/L$。该稿在 $\log T$ 表示中每阶以 $L/c$ 支付系数倒数，故任意固定整数 $m,N$ 都有
$$
       \|T^m (1+M^2)^N\widetilde\psi\|
            +\|(1+M^2)^N\widetilde\psi\|
                         \le C_{m,N} (1+L)^B p_{m,N}(f).
$$
$p_{m,N}$ 是有限阶 Schwartz 半范数。确实所有固定阶 $J$ 导数按协变性微分词的各测试窗，代价仍是盒半径的多项式。先在张量窗上作，联合窗用相同的 Schwartz 核分离。有限个实、虚、反序项分别估计。

当 $s\le2m-1/2$，$m\ge1$，有
$$
    \operatorname{Dom}S^m\hookrightarrow C_0(\mathbb R_k;\mathcal K_s),
      \qquad
     \int_{\mathbb R}(1+\lambda^2+\xi^2)^{-2m}d\xi
                      =C_m(1+\lambda^2)^{-2m+1/2}.
$$
直接对位置频率 $\xi$ 用 Cauchy 即得，连续消失性先取光滑截断再按图稠密延拓。因此 $(1+M^2)^N\widetilde\psi$ 已在 (1) 所需的图内，有关于 $L$ 的多项式上盖。

## 只在迹图移回

若移回的参数为 $u,v$，所余乘子为
$$
        e^{ibv+iuk^2/(2b)}
                    \frac{e^{iu M^2/(2b)}}{(1+M^2)^N}.
$$
第一因子对每个 $b$ 保持 $C_0(\mathbb R_k;\mathcal K_s)$。第二因子使用实质量变量 $\lambda$ 的偶乘子。取整数 $n>s+1$，再取 $2N>n+1$，则
$$
    \sup_{b\in I}\int_{\mathbb R}(1+|t|)^s
       \left|\mathcal F_{\lambda\to t}
               [(1+\lambda^2)^{-N}e^{iu\lambda^2/(2b)}]\right|dt
                         \le C_{s,I,n,N}(1+|u|)^n .
                                                                    \tag{2}
$$
确实零到 $n$ 阶导数的一次范数有同一上盖，远端分部 $n$ 次即可。由[余弦传播 (2)][rest]的长度分层证明，余弦在 $\mathcal K_s$ 上至多按 $1+|t|^s$ 增长。故 Fourier 反演使 (2) 的乘子在该图连续，且普通空间中就是原乘子。于是 (1) 在有界支撑成立，代价仅多 $L$ 的固定幂。对 Schwartz 窗按单位盒分割，快降吸收此幂，得 (1)。这一步没有要求任意法向平移保持整个 $\operatorname{Dom}T^m$。

在一组固定互类空点附近，允许把相对位置试窗取到该点及其任意固定阶导数，保留共同平移窗。此时改用 07 [共线词的两带估计][point]。对紧支共同平移，移动到窄截锥后，任意阶共同平移及推进导数的普通向量、反序共轭向量都强收敛。理由是对输出能带用统一的点导数上盖和近邻连续性，去高频按共同时间转移分部。推进微分只使相对点导数及共同窗导数增加有限次。故前节应用于差向量再用 (2)，在所需的迹图也收敛。非紧支 Schwartz 共同窗分单位盒用相同多项式上盖。

## 在更高阶比较调和初值

对 $0\le s\le3/2$，$C\in\mathcal K_{-s}$，$\cos(tM)C=C$，取任意非零 $g\in C_c^\infty(0,\infty)$。定义
$$
   L_g(\psi)=\int\overline{g(b)}
              \langle C,\psi(b,0)\rangle\frac{db}b .
$$
则 t16y [磁词稿 (2)、(4)–(5)][word] 仍成立。特别若全部磁词在互异共线点的全部 $u,v$ 导数读数为零，则 $C=0$。说明所需改动。

* (1) 使 $L_g$ 作用于词给出温和分布。该稿 (4) 的共同平移律只用 $a\psi_f$ 的同一迹界、$M^2$ 的闭性和余弦传播，故仍可逐字使用其证明。后缀谱支撑取普通 Hilbert 空间向量。普通向量为零时 (1) 的像也为零，因为有连续的 $k$ 版本。故该稿 (5) 的谱支撑及其解析波前、互类空与全管唯一性不变。
* 在整个 $\operatorname{Dom}T$ 上有 $|L_g(\psi)|\le C_g\|C\|_{-s}\|T\psi\|$，用 $m=1$ 的迹嵌入即可。用该稿末节的截锥内磁词实稠密性，先按普通范数逼近，再以固定实紧支推进核卷积，由 [本端加强图核](slow.md#长度图提升) 在 $T$ 图中逼近。因此若全部磁词分布为零，$L_g$ 在 $\operatorname{Dom}T$ 也为零。所用稠密词都在窄截锥内，确已在此域。不需要每份未移动的任意 Schwartz 磁词均在整个 $T$ 图内。
* 代入 $g(b)\chi(k)u$，$\chi$ 光滑紧支、$\chi(0)=1$，$u\in\mathcal K_2$，再用 $\mathcal K_2$ 在 $\mathcal K_s$ 中稠密即得结论。若只知翻号奇的 $C$，只需奇数词。

**边界。** (1) 在 $b$ 离零的紧带上成立。有限能量与局域性的输入仍按原稿候选链。只核对新增的正则因子、图阶和取迹版本，不主张对所有实时间算子普遍有此图上盖。

[word]: ../../../20261211-scale-rigidity/sphere/word.md
[rest]: ../../../20261211-scale-rigidity/sphere/rest.md
[domain]: ../../../20261211-ising-c4-08-even-spectrum/ward/domain.md#紧局域向量的-q-域
[point]: ../../../20261211-ising-c4-07-radial-comparison/pole/word.md#光滑性与角频率
