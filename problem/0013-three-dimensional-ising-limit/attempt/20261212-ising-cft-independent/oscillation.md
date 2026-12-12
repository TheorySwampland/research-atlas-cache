# 大截面上传递本征函数的局部振荡

接[柱传播 (3)–(7)](cylinder.md)。本页给 t16v [零模稿 (4)–(7)](../20261211-tangent-uniqueness/harnack/zero.md)和[低动量稿 (4)](../20261211-tangent-uniqueness/harnack/particle.md)在当前二维块网的推导，保持对横周期和温度窗一致的常数。

对层函数 $F$ 置
$$
  A(F)=\max_i\operatorname{osc}_i F,\quad
  B(F)=\max_{i\ne j} e^{\eta d(i,j)}\operatorname{osc}_{ij}F,\quad
  \|F\|_v^2=M^{-1}\operatorname{Var}_\pi F .
$$
混合差是分别改动两块时的四项差的最大模。$\eta>0$ 固定充分小。将函数用逐块揭示的条件期望鞅分解，每次增量的绝对值由[同层 (5)](cylinder.md)至多为 $C A(F)$，故 $\|F\|_v\le C A(F)$。

**结论。** 若 $F$ 是确定横动量的非常数本征函数，$\|F\|_v=1$，能量 $E$ 满足 $m_b\le E\le5m_b/4$，则
$$
        c\le A(F)\le C,\qquad B(F)\le C,\qquad
                   |\Delta_e F|\le C R_e .
 \tag{1}
$$
可取复值。对至多两个正交单位本征函数的单位线性组合，前两项的上界及最后一项仍由三角不等式成立，下界由方差成立。

## 混合差的改进

对 $n\ge C_*a$，
$$
       A(P^n F)\le C e^{-m_b n} A(F),\qquad
       B(P^n F)\le C A(F)+ C S_n^2 B(F).
 \tag{2}
$$
第一项直接是[传播 (5)–(6)](cylinder.md)。第二项只需看相距 $d$ 足够大的两个输入块 $i,j$。在输出层取离它们各至多 $d/4$ 的块集 $L,H$。用 $u,v\in\{0,1\}$ 分别编号两块的给定值。设 $\mu_{uv}$ 为输出 $L$ 以外记录 $w$ 的律，$F_{uv}(w)$ 为给出 $w$ 后 $F$ 的条件均值，$D_v=F_{1v}-F_{0v}$。第一块的差写作
$$
                   \mu_{1v}D_v+(\mu_{1v}-\mu_{0v})F_{0v}.
$$
$F_{0v}$ 对每个 $L$ 外块的振荡至多 $CA(F)$，因该块改变对 $L$ 的同层影响可和。故第二项至多 $C e^{-c_1d} A(F)$。又 $\|D_1-D_0\|_\infty\le C e^{-c_1d}A(F)$，因为给定 $w$ 后 $j$ 对 $L$ 的影响指数小。只余 $(\mu_{11}-\mu_{10})D_0$。$D_0$ 的上确界至多 $C A(F)$，故 $H$ 外的贡献也指数小。对 $k\in H$，
$$
  \operatorname{osc}_k D_0
      \le C\sum_{l\in L}K_{il}(n)\operatorname{osc}_{lk} F
                              + C e^{-c_1 d} A(F) .
$$
先保留 $L$ 的两个条件核，用 $i$ 对 $L$ 的影响作用于 $k$ 的差分，再改两个条件核，用 $k$ 到 $L$ 的同层远距上界。乘 $K_{jk}(n)$ 求和，第一项用三角不等式 $d\le d(i,l)+d(l,k)+d(k,j)$ 及[加权行和](cylinder.md)，第二项取 $\eta<c_1$。所有二维尾求和的多项式因子可通过缩小 $c_1$ 吸收，得 (2)。

## 由单位体积方差控制一次振荡

若 $F$ 是中心化、确定横动量的层函数，任意 $\epsilon>0$ 下有
$$
 A(P^{C_* a}F)\le\epsilon(A(F)+B(F))+C_\epsilon\|F\|_v .
 \tag{3}
$$
$C_*$ 为足够大的固定整数。给一个边长至多 $l$ 块的方形 $J$，令 $W_J=F-E_\pi(F\mid J^c)$，则
$$
   \|W_J\|_\infty\le C_l A(F),\qquad
   \operatorname{osc}_k W_J\le C_l e^{-c d(k,J)}(A(F)+B(F)) \quad(k\notin J).
$$
证明第二式时先从 $F$ 减去把 $J$ 固定为参考图样的函数，此操作不改 $W_J$。所余函数的 $k$ 振荡由逐块混合差的和控制，其条件均值还需加上 $k$ 对 $J$ 的同层影响。

按 $M$ 枚块平移 $W_J$，各自再乘单位相位，使其与 $F$ 的内积均为 $\mathbb E|W_J|^2$。这些平移之和的二范数至多 $C_l\sqrt M(A+B)$。确实，相距 $d$ 的两项，分别条件到距支撑 $d/4$ 以内的记录，舍去的振荡总和指数小。两个保留区域的图样密度误差由[分块赔率](cylinder.md#改变输入块)至多为 $C_l(1+d)^4e^{-c d}$。近对用确定性上界。对块距求和即可。与 $F$ 作内积得
$$
              \mathbb E|W_J|^2\le C_l\|F\|_v(A(F)+B(F)).
 \tag{4}
$$

固定输入块 $i$，在输出层取以它为中心的 $l\times l$ 块方形 $J$，必要时覆盖整层。$E_\pi(F\mid J^c)$ 对各外块振荡至多 $CA(F)$，因同层影响行和有统一上界。传播后其 $i$ 振荡至多 $C e^{-c l}A(F)$。对所余 $W_J$，用其平稳条件期望截到再外扩 $K$ 块的区域，造成的确定性误差至多 $C_l e^{-c K}(A+B)$。对截后的函数，给定任意输入层时的绝对均值由密度比上界至多为 $C_{l,K}\|W_J\|_2$，条件截断不增二范数。先选 $l,K$，再用 (4) 和 Young 不等式，得 (3)。这个顺序不把大密度倍数乘到截断误差上。

## 慢向量

对 (1) 中的 $F$，取 $n=N_*a$、$N_*$ 大固定，由[柱 (4)、(6)](cylinder.md)有 $C e^{En} S_n^2\le1/2$。在 (2) 中移项得 $B(F)\le C_{N_*} A(F)$。再在 (3) 取 $\epsilon$ 充分小并用 $Ea\le C$，得到 $A(F)\le C\|F\|_v$。最后用[单站差 (7)](cylinder.md)于 $P^a F=e^{-Ea}F$ 即得 (1)。
