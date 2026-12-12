# 有限静止自旋中的内部调和初值

Lacia，ising-c2-08。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，磁二点取 $K_X(1)=1$。沿用 06 [短长度有限自旋 (1)][short]、t16w [单磁谱及长度 (1)–(2)][scalar]、t16y [局部调和 (1)–(5)][ims]和[正密度 (1)–(4)][density]所用的候选前提。沿用增广网及其中磁波和真实光面长度的识别。下文构造 [局部调和稿][ims] 所需的初值，不用先给无穷远磁源的历史估计。尤其未用整锥标准、自由变分取等、变换间的强对易或磁二点纯幂。

## 假设和结论

写 $\mathcal K$ 为内部空间，$\Lambda$ 为真长度，$M$ 为质量，$S$ 为整数静止自旋，$J$ 为单磁列，$\Phi=J1$ 按质量紧带或质量型反对偶读。置
$$
 \begin{aligned}
       h(t)&=\sqrt{K_X(1/t)/t},&
       V_t&=J[t^2/(m^2+t^2)],&
       n(t)&=\int\frac{t^2}{m^2+t^2}d\rho_X(m)\asymp h(t)^2,\\
       L_r&=\mathbf1_{\Lambda\le r},&
       B_t&=\mathbf1_{0<M\le t},&
       P&=JJ^* .
 \end{aligned}
$$
取包含单磁列的闭子空间 $\mathcal L$，限翻号奇。增加以下假设
$$
              L_r\mathcal L\subset\mathcal L\quad(r>0),\qquad
              \mathcal L\subset\mathbf1_{|S|\le j}\mathcal K
                  \quad\text{某个固定有限 } j .                       \tag{1}
$$
没有假定 $\mathcal L$ 约化 $M$。可取磁列的最小长度扩张，即 $\{L_rV_t:r,t>0\}$ 的闭张成。特别地，[无磁外分量 (1)、(6)](../charge/compress.md)给出 (1) 且 $j=0$，其输入仅要求 $\Lambda^2 V_t\in\operatorname{ran}P$ 于正轴内有聚点的一列 $t$。一般切线上的 (1) 未证。

存在唯一相容的 $C_r=L_r C\in\mathcal L$，对所有 $r,t>0$ 有
$$
 \boxed{\begin{aligned}
   \|C_r\|&\asymp h(1/r)^{-1},\\
   \|L_r V_t/n(t)-C_r\|
            &\le C_j\,\frac{\min\{1,(rt)^\eta\}}{h(1/r)},\\
    \langle\phi(M)y,C\rangle
                &=\overline{\phi(0)}\langle y,C\rangle,\qquad
       \langle J\phi,C\rangle=\overline{\phi(0)} .
 \end{aligned}}                                                     \tag{2}
$$
末行取任意偶 Schwartz 函数 $\phi$ 和任意紧长度支撑的普通 $y\in\mathcal K$，内积右线性。这里的唯一性指满足第二行的初值。某个 $\eta>0$ 与各常数可对 $X$ 一致，只用固定自旋带及上游常数。特别得到全重数的内部初值，磁标定为一。与 02 [共同谱带初值 (1)–(6)][infrared] 的对象不同，此处没有剩余外动量，截断用一轴的内部长度。

## 归一化和幂余

记 $\delta_-=\alpha-1/2,\ \delta_+=\beta-1/2$，有 $0<\delta_-\le\delta_+<1/4$。对 $u\ge t>0$，$h(u)/h(t)$ 介于 $c(u/t)^{\delta_-}$ 和 $C(u/t)^{\delta_+}$。累计质量 $\rho_X([0,t])\asymp h(t)^2$ 及 $n(t)$ 的比较见 t16y [无历史平均](../../20261211-scale-rigidity/lacunary/average.md)。缩小 [06 短长度 (1)][short] 的 $\eta$ 使 $\eta+2\delta_+<2$，并在该稿取 $\max(j,2)$。

对任意 $w\in L_r\mathcal L$，06 给复线性 $c(w)$，模至多 $C_j\|w\|/h(1/r)$，且
$$
       \|B_u(w-c(w)\Phi)\|\le
          C_j(ru)^\eta h(u)\|w\|/h(1/r)\qquad(0<u\le 1/r).
$$
由低质量累计下盖，改变容许半径不改系数。故在这些闭空间的 Riesz 代表 $C_r$ 相容。因为 $L_r$ 保持 $\mathcal L$，$L_rV_t$ 本身就在该空间。对 $rt\le1$ 写
$$
       \langle V_t,w\rangle-c(w)n(t)
                         =\langle V_t,w-c(w)\Phi\rangle .
$$
右侧在 $M\le t$ 上至多 $C_j(rt)^\eta h(t)^2\|w\|/h(1/r)$。在 $u/2<M\le u,\ t<u\le 1/r$ 按二幂切带，费用相对此界至多 $C(u/t)^{\eta+2\delta_+-2}$，末段截在 $1/r$。在 $M>1/r$ 上直接以普通范数和累计质量，费用至多 $C_j(rt)^2 h(1/r)\|w\|$，除以 $n(t)$ 后仍可吸收。因而 (2) 第二行在 $rt\le1$ 成立。其余用 $\|V_t\|\le\sqrt{n(t)}$ 及 $h$ 的比较即可。

若 $\phi$ 偶 Schwartz，$y$ 长度紧支，则 $\phi(M)y$、$J\phi$ 的长度尾均快降。前者由余弦传播速度一，后者由[单磁长度支撑 (2)][scalar]配合光滑 Fourier 二幂分片，反变换的任意固定质量阶衰减可由分部给出。故 (2) 第二行允许在这两类向量上取配对极限。另一方面 $\|(\phi(M)-\phi(0))V_t\|=O_\phi(t^2)$ 在 $0<t\le1$ 成立，因为 $|\phi(m)-\phi(0)|\le C_\phi\min(m^2,1)$，而 $(1+m^2)^{-1}$ 在磁谱上平方可积。再用 $t^2/n(t)\to0$ 和概率测度 $t^2d\rho_X/((m^2+t^2)n(t))$ 趋向零点，得末行。此处测试 $y$ 无需在 $\mathcal L$ 内。最后取 $\phi(m)=\chi(rm)$，$\chi(0)=1$ 且 $\chi$ 为 Fourier 支在 $[-1,1]$ 的偶 Schwartz 函数，则 $J\phi$ 长度至多 $r$、范数至多 $C h(1/r)$，给出首行下盖。

## 正轴和变分差

依 [局部调和 (1)–(5)][ims] 和 [正密度 (1)–(4)][density]，有 $d\|C_r\|^2=w(r)dr$，且 $w>0$ 几乎处处。该稿正密度 (2) 取 $t=c/r$ 并选足够小的固定 $c$，用 (2) 首行，再用 Cauchy，得
$$
        \int_0^r w(s)ds\asymp h(1/r)^{-2},\qquad
        \int_0^r\frac{ds}{w(s)}\asymp r^2 h(1/r)^2
                              \qquad(0<r<\infty).                  \tag{3}
$$
取 $D_w(t)$ 为 $g(0)=1$ 的径向一阶图中 $\int(|g'|^2+t^2|g|^2)w$ 的最小值。代入从一平滑降至零、支在 $[0,1/t]$ 的固定换元窗，再用磁端下盖，得到
$$
            1\le n(t)D_w(t)/t^2\le C_j\qquad(t>0).
                                                                    \tag{4}
$$
按 t16y [自由变分取等 (1)](../../20261211-scale-rigidity/lacunary/saturation.md)，若一处左等号成立，则这条实际切线整场伸缩固定。这里仍没有把常数上盖变成一。特别地，(3) 只控制从零起的区间，并未取得任一内段上的点态密度比。

[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[ims]: ../../20261211-scale-rigidity/lacunary/ims.md
[density]: ../../20261211-scale-rigidity/lacunary/density.md
[infrared]: ../../20261211-ising-c4-02-entropy/front/infrared.md
