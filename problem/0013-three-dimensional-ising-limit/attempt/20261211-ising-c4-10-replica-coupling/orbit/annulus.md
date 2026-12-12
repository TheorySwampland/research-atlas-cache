# 压力投影的孤立零点迫使自旋逃逸

ising-10，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。固定一枚实际切线 $X$。采用[压力投影 (1)–(6)](leak.md)、[共同导数 (1)–(3)](common.md)及其候选上游。只在最后使用 07 [近单点零质量列 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/commutator/low.md)。记 $M$ 为内部质量，$S$ 为整数静止自旋，$r=\Lambda$ 为真长度。这里的 $C_i$ 是磁标定为一的全重数调和初值。

## 开轴上的强收敛

设 $X$ 不固定而在一枚 $z>0$ 有 $d(z)=0$。取任意使 $d_{C_i}(z)\to0$ 的列。沿用压力投影稿的 $U=U_z,\ V=\mathcal D U,\ p=|U|_r^2,\ E,\ R,\ a=a_z$。则
$$
    \boxed{\qquad
       \|\mathbf1_{l\le r\le L}(C_i-a U)\|\to0
                        \qquad(0<l<L<R).
     \qquad}                                                       \tag{1}
$$
因此各固定正长度以内必有的发散只发生在零端。这一结论不需要先取收敛子列。

确实，按定义可取光滑紧支、近零常数的 $b_i$ 使 $b_i C_i\to r^2 U$ 于质量一阶图。由共同导数及压力投影稿 (2)–(3)，有
$$
 \begin{aligned}
       b_i' C_i &\longrightarrow (2r-r^2 E/p)U
                                       &&\text{于普通范数，限于 }(0,R),\\
       \langle U,C_i\rangle_r&=p a,\qquad
             a'=E a/p,\qquad a(0)=1/E(0).
 \end{aligned}
$$
投到 $U$ 的长度乘法空间，在 $[0,L]$ 上得到
$$
       b_i\longrightarrow b=r^2/a,\qquad
       b_i'\longrightarrow b'=(2r-r^2 E/p)/a
                                  \quad\text{于 }L^2(p\,dr).         \tag{2}
$$
这里 $a$ 有正下界及有限上界，且 $\int_0^L p^{-1}<\infty$。由 Cauchy，导数在一次范数收敛，再由函数自身的加权二次收敛定常数，所以 $b_i\to b$ 在 $[0,L]$ 一致。对 $[l,L]$ 可直接除以 $b_i$，得 (1)。

## 零端的代价

固定实光滑 $\chi$，支在 $[0,L]$ 且近零为一。令 $w_i=\chi(C_i-aU)$。有
$$
 \boxed{\begin{aligned}
       \|w_i\|&\to\infty,\qquad
       \|\mathbf1_{r\ge l} w_i\|\to0\quad(l>0),\\
       M w_i&\to h\quad\text{于普通范数},\qquad
       \|h\|^2=\frac{m_z-E(0)}{E(0)^2}>0 .
 \end{aligned}}                                                     \tag{3}
$$
$h$ 与 $\chi$ 无关。第一行用压力投影稿的第一种充分条件排除任何有界子列，再用 (1)。对第二行，混合 IMS 给
$$
   \|M(\chi C_i-\chi C_j)\|=\|\chi'(C_i-C_j)\|\to0 .
$$
按压力投影稿 (5) 的导数逼近可在 $\chi a U$ 使用共同导数乘法式。由 $a'=Ea/p$ 和 $V=-EU/p$，
$$
       \mathcal D(\chi a U)=\chi' a U,\qquad
       \mathcal D w_i=\chi'(C_i-aU)\to0 .
$$
记 $\mathfrak r=\mathfrak m-\langle\mathcal D\,\cdot,\mathcal D\,\cdot\rangle$。它消去 $\chi C_i$，故
$$
     \lim_i\|M w_i\|^2
       =\mathfrak r(\chi aU,\chi aU)
       =(m_z-E(0))a(0)^2 .
$$
末式由同稿 (5) 减去共同导数的平方及普通 $z$ 项，按 $E'=-E^2/p-zp$ 分部。若 $E(0)=m_z$，同稿 (6) 后的约化与重建给 $X$ 固定，矛盾。两份 $\chi$ 的差在零附近消失，代入同一范数计算即给相同极限。另有 $h\perp M\mathcal G$，因为 $\mathfrak r$ 消去 $\mathcal G$ 且 $\mathcal D w_i\to0$。

令 $c_i=w_i/\|w_i\|$。此列的质量与长度分别在零集中，故 07 的上述候选估计给
$$
             \boxed{\quad
                \|\mathbf1_{\{|MS|\le B\}} c_i\|\to0
                           \qquad(B<\infty).
                    \quad}                                        \tag{4}
$$
把 $w_i$ 换为 $\chi C_i$ 再归一不改 (4)。未把自旋谱投影与长度截断交换。这里也没有把 $M w_i$ 的强极限认作通常零长度向量。

## 与单磁长度扩张的接口

若有一闭空间 $\mathcal L$ 同时约化 $M,\Lambda$，包含单磁空间，且 $\mathcal L\subset\ker S$，则对非固定 $X$ 的**每一枚** $z>0$ 都有 $d(z)>0$。事实上用 $P_{\mathcal L}C_i$ 替换初值。投影逐长度截断相容，保持增长上盖、余弦调和性和磁标定。因 $r^2U_z\in\mathcal L$，投影后的图误差不增。于是同一论证给 (4)，但这时 $c_i\in\ker S$，矛盾。按压力投影稿末段，在每个正紧参数区间上也有共同正下界。此处亦可不用 07，直接用 06 [短长度 (1)](../../20261211-c4-06-exterior-response/disk/short.md) 于支在 $r\le L$ 的自旋零单位列。其低质量投影范数随质量门槛趋零一致消失，与 (3) 相悖。

特别是 08 [最小长度扩张 (1)、(6)](../../20261211-ising-c4-08-even-spectrum/charge/compress.md) 在所有 $s>0$ 有 $\Lambda^2 U_s$ 仍在单磁空间时给出这样的 $\mathcal L$。在该附加前提下，只需另一份单参数压力投影下确界为零就能选择固定点。**尚未由单磁封闭本身推出这份投影余量为零。** 一般情形下一步是检验 (3) 中的非零 $h$ 是否能出现，单有归一后的高自旋逃逸并未排除此事。
