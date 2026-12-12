# 每加一层的相对损失也是二次小量

采用[无缝稿 (5)–(6)](ledger.md)、[双向相对传递](relative.md)、[同根稿 (2)、(5)](pairloss.md)和[有号首项][signed]的记号与候选前提。允许接触、硬钉和任意小的前缀梯度。这里 $0$ 不施场，全部站非负，$h$ 有限支撑，$g_j^2=G(0,2^j e_1)$，$t_j=g_j Q(h_j)\le\epsilon$，$H_j$ 为截至 $j$ 的前缀，$B_j=b_0(H_j)$。固定 $\epsilon$ 足够小，则
$$
        \boxed{\quad 0\le\log(B_{j-1}/B_j)\le C\epsilon^2.\quad}    \tag{1}
$$
[无缝稿](ledger.md)在这一项上多一个 $\log(1/\epsilon)$。这里的改进来自把内层中心化读数的非主部分相对于真实 $B_j$ 控制成一阶小量。

## 一层的中心化读数

记 $U_j=W_{H_j}$ 为归一权，$m_j=E[\sigma_0 U_j]$，$F_j=U_j(\sigma_0-m_j)$，初值 $U_{-1}=1$，$F_{-1}=\sigma_0$。令 $\pi_j$ 表零场条件到半径 $M2^j$ 的界面 $S$，$M$ 固定充分大。声称
$$
         \|\pi_j(F_j-F_{j-1})\|_1\le C g_j B_{j-1} t_j.             \tag{2}
$$
由[无缝稿 (5) 后的归纳](ledger.md)，
$$
        B_{i-1}/B_i\le 1+C\epsilon^2\log(1/\epsilon)
$$
已知，故前后固定层数之比至多二。先估
$$
          0\le m_j-m_{j-1}\le C g_j t_j B_{j-1}.                   \tag{3}
$$
由 GHS 把共同背景减至 $H_{j-N}$，$N$ 固定充分大。沿新增 $h_j$ 积分，以[双向相对传递 (1)](relative.md)用于 $\sigma_0$ 和新增方向，内侧 $H_{j-N}$，外侧 $s h_j$。磁化增量至多 $C B_{j-N} E_{h_j}\sigma_0$，后者由[环带磁化](../annulus.md)支付。$j<N$ 时只用 GHS，负环前缀为空。

令 $p=\pi_j U_{j-1}$，$p'=\pi_j U_j$，$a,a'$ 表两种场下给定 $S$ 后的原点磁化。相对密度使 $p,p'$ 及其倒数有共同上盖，另有
$$
                \|p'-p\|_\infty\le C t_j .
$$
为此在 $h_j$ 的作用站各加叶，键为相应剂量。叶自由时是旧场，固定正号时为新场。由[任意共同场赔率 (3)][odds]，$p'/p$ 偏一由撤去旧场后叶组与 $S$ 分别接线所得二点控制。此二点为 $O(t_j)$ 且至多 $1/4$，见[真幅度 (2)][ampl]。

由 FKG，$a'\ge a$，$a$ 递增且 $p'$ 律随机支配 $p$ 律。因此
$$
               E[p'(a'-a)]\le m_j-m_{j-1}.
$$
这一步只用一次范数，无须逐图样上盖 $a'-a$。又 $p(a-m_{j-1})=\pi_j F_{j-1}$ 由[相对投影 (3)](relative.md)上盖为 $C g_j B_{j-1}$，故
$$
      \pi_j(F_j-F_{j-1})
           =p'(a'-a-m_j+m_{j-1})+(p'-p)(a-m_{j-1})
$$
给 (2)。

## 传递到前缀之外

若 $P$ 是半径 $r\gg M2^m$ 的界面，$\Pi$ 表条件到 $P$，$g(r)^2=G(0,\lfloor r\rfloor e_1)$，则
$$
    \|\Pi U_m-1\|_\infty\le C\epsilon,\qquad
    \|\Pi F_m-B_m\Pi\sigma_0\|_\infty\le C g(r) B_m\epsilon.       \tag{4}
$$
前者由[真幅度 (3)][ampl]及 $Q(H_m)\le\sum_{j\le m} t_j/g_j\le C\epsilon/g_m$。对后者把 $F_m$ 从 $F_{-1}$ 逐项加回，先用 (2)，再用[有号首项 (1)][signed]。每一项减去 $(B_j-B_{j-1})\Pi\sigma_0$ 后上确界至多
$$
                  C g(r) B_{j-1} t_j (2^j/r)^\gamma.
$$
由于 $B_{j-1}/B_m\le (1+C\epsilon^2\log(1/\epsilon))^{m-j+1}$，取 $\epsilon$ 足够小后可按几何级数求和，得 (4)。

## 还原相对费用

取固定足够大的 $N$。令 $v=h_{[j-N,j]}$，$u=H_{j-N-1}$，$U=H_{j-2N-1}$。$U$ 在以下公式中是剂量。由 (4) 和[同根稿 (5)](pairloss.md)的同一代数，
$$
        |b_0(U+v)-b_0(U)b_0(v)|\le C_N b_0(U)\epsilon^2.             \tag{5}
$$
确实取 $r=2^{j-N-1}$，内侧将 $F_{j-2N-1}/B_{j-2N-1}$ 和 $U_{j-2N-1}$ 投到该处，偏离两基准的误差分别为 $C g(r)\epsilon$ 和 $C\epsilon$。外侧 $W_v-1$ 投到距离其支撑至少 $c r$ 的内外两界面后至多 $C_N\epsilon$，用[小组投影 (5)](packet.md)。按所引代数，每项误差都带内外各一份偏差，磁荷的代价至多 $C_N/g(r)$。若前缀为空则 (5) 精确取等。

又由[同根交叉压强 (2)](pairloss.md)，原图和删图的 $I(U,v)$ 都为 $O(\epsilon^2)$，因为所有跨切口项可用几何级数求和。故由 (5) 得
$$
           E_*[Y(U) X(v)]\le C_N b_0(U)\epsilon^2
$$
其中 $1-b_0(v)\le C_N\epsilon^2$ 用[无缝稿 (3)](ledger.md)。在同稿 (5) 的证明中把新加段取成单环 $h_j$，重叠组取前 $N$ 环，便得
$$
      B_{j-1}-B_j\le E_*[Y(U)X(v)]+2 I_G(u,h_j) B_{j-1}.
$$
第二项仍为 $O(\epsilon^2)B_{j-1}$，首项用固定步前缀比即可，得到 (1)。$j\le2N$ 亦可直接用[无缝稿 (3)](ledger.md)。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[ampl]: ../../20261211-ising-kac-fold/amplitude.md

## 弱幂包络

还可让右边逐层衰减。存在 $p_0>0$，对固定 $0<p<p_0$，若
$$
                 t_j\le \min(\epsilon,a 2^{-pj})\quad(j\ge0),
$$
则对任意 $a>0$，
$$
               \log(B_{j-1}/B_j)\le C\min(\epsilon,a 2^{-pj})^2.   \tag{6}
$$
具体令 $d_j=\min(\epsilon,a 2^{-pj})$。在 (4) 的求和中用 $d_i\le 2^{p(m-i)}d_m$，取 $p$ 小于有号首项和滑动幂指数之半，$\epsilon$ 仍充分小，便可把 (4) 右边换成 $d_m$ 及 $C g(r)B_m d_m$ 的相应上盖。式 (5) 的间隔与外组宽度固定，故右边换成 $C_N b_0(U)d_j^2$。跨切口压强按[同根稿 (2)](pairloss.md)用同一几何求和，固定 $N$ 个环的损失用 $C_N d_j^2$。前缀比仍用原先的粗界即可。这证明 (6)。
