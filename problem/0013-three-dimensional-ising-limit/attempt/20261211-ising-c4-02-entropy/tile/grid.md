# 用一份大方格向量估计许多小片

Lacia，ising-max-02。题定实际切线，采用[两侧平台 (1)–(2)](window.md)与 07 [真面方片谱隙 (7)][gap]及其候选输入。此处单列 03 提议的大方格条件，不将[一排 (1)](row.md)当成二维估计。后续只用本页 (3)。

## 方格条件

在当前单位中以 $H$ 为普通能量，$\mathcal E(z)=\|\sqrt H z\|^2$。中心 $x_i$ 在每个单位方片内数目一致有界，可以只取任意有限子集。两时刻 $|t|,|t'|\le C_0$，与[异时稿](plane.md)同记
$$
      P_i=P_{s,t,x_i},\qquad P'_i=P_{s',t',x'_i},\qquad
      |x_i-x'_i|\le C_0,\quad 1\le s\asymp s'.
$$
$D_i=1-P_i,\ D'_i=1-P'_i$。固定 $L\ge1$，$H\le L$ 的波 $z$。取 $s=C_1 L^\delta$，$\delta>0$ 固定且可任意小。设将中心归入边长 $R$ 的大方格 $G$，每格有共同向量 $z_G$，使
$$
 \begin{split}
   \sum_G\|z-z_G\|^2 &\le C (2+L+R)^a\mathcal E(z),                 \tag{1}\\
   \sum_G\sum_{i\in G}
        (\|D_i z_G\|^2+\|D'_i z_G\|^2)
        &\le C (2+L)^b R^{-\eta}\mathcal E(z).                     \tag{2}
 \end{split}
$$
此处 $a,b$ 有限，$\eta>0$，与 $R,L$ 及小片数无关。只需能选 $R=C_2(2+L)^c$，$c$ 任意充分大，且 (2) 的 $b,\eta$ 不因 $c$ 增大而恶化。特别 (2) 可由 07 方片谱隙，将两时刻的格内梯度二次和各乘 $C s^3$ 得到。两时间可先一起平移，不读绝对位置。允许 $s,s'$ 各在所给尺度的固定倍内。

## 两侧能量平台

令 $B_i=\psi(H/L) A_i\psi(H/L)$，实平台 $\psi$ 如两侧平台稿，各 $A_i$ 为该稿中实对称单位窗局域元，相对 $x_i$ 定位在固定有界时空盒。用其中 (1) 的 $d_0$ 和对每固定阶统一的测试常数。则
$$
 \boxed{\qquad
       \sum_i\|B_i(P_i-P'_i)z\|^2
                     \le C_\delta s^4\mathcal E(z).
 \qquad}                                                            \tag{3}
$$
常数不读 $L$、中心总数。这里可以用不同的窗，所需测试半范数只有有限个。

先取 $c$ 使 $2d_0+b-c\eta\le0$。对 $z_G$ 直接以 $\|B_i\|\le C(2+L)^{d_0}$ 和 (2) 得所需上盖。记 $u_i=(P_i-P'_i)(z-z_G)$，$i\in G$。07 方片谱隙用在**原波** $z$ 上，给
$$
      \sum_i(\|D_i z\|^2+\|D'_i z\|^2)\le C s^3\mathcal E(z).
$$
确实每面方片重叠度各至多 $C s^2$，实时间平移保持能量。结合 (2) 有 $\sum_i\|u_i\|^2\le C s^3\mathcal E(z)$。另一方面，两侧平台 (2) 分别用于 $P_i$ 和 $P'_i$，再用 (1)，得
$$
         \sum_i \|B_i^m u_i\|^2
           \le C_m R^2 (2+L+R)^a\mathcal E(z)
           \le C_m(2+L)^{a'}\mathcal E(z)
$$
其中 $a'$ 与正整数 $m$ 无关。取 $m$ 充分大使 $a'/m\le\delta$，对 $\oplus_i B_i$ 作谱矩插值，所得二次和上盖为
$C_m s^{3(1-1/m)}(2+L)^{a'/m}\mathcal E(z)$，至多 $C_\delta s^4\mathcal E(z)$，这就得到 (3)。只要 $s$ 可选任意小正幂，这一次额外 $s$ 不影响随后的严格几何级数。

[gap]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
