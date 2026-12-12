# 一批同向硬翻对每一站的影响

采用[硬翻稿 (1)–(5)](flip.md)及其有限图候选输入。这里把远端换成任一枚尚未钉住的 $j$，允许 $j$ 离所改站很近。$S$ 是有限读数集，$j\in S$。给出 $s\in\{-1,1\}^{S\setminus\{j\}}$ 后，写
$$
          m_j(s)=E[\sigma_j\mid\sigma_{S\setminus\{j\}}=s],
             \qquad \ell_j(s)=\operatorname{arctanh}m_j(s).
$$
$\ell_j$ 为条件对数赔率的一半，与远端磁荷 $\ell$ 不同。对任意非空 $A\subset S\setminus\{j\}$，令
$$
      A_r=\{i\in A:r\le |i-j|_\infty<2r\},\qquad
      U_j(A)=\sum_{r=1,2,4,\ldots} q_r C(A_r).
$$
$C$ 是原格全正硬钉的远端磁荷；$q_r=G(0,re_1)$。另写 $m_{kj},\ell_{kj}$ 表把整张表搬到 $kS$ 后的对应量。$a,b$ 沿用[隐号稿](hidden.md)的滑动磁幂。

## 同一张权表的两个方向

存在只依 $A,j$ 的 $w_i\in[0,1]$，$i\in A$。写
$$
         \lambda_i=G(i,j)w_i,\qquad
         L=\sum_{i\in A}\lambda_i\asymp U_j(A).
$$
则对任意两张各层基准图样 $s,t$ 有下列估计。取 $A_X,A_Y\subset A$，分别只在 $s,t$ 的负号处翻正。若
$$
                 \Delta_i m_j(s)\ge\zeta G(i,j)\quad(i\in A_X),
$$
则
$$
 \boxed{\begin{aligned}
          \ell_j(s^{A_X})-\ell_j(s)
               &\ge c_\zeta\sum_{i\in A_X}\lambda_i,\\
          \ell_{kj}(t^{A_Y})-\ell_{kj}(t)
               &\le C k^{b-2a} L .
 \end{aligned}}                                                    \tag{1}
$$
第一行只要求对实际改动的站有下盖。第二行没有条件下盖要求。换成磁化 $m$ 的同向变化也成立，由有限能量 $|m|\le\tanh(6\beta_c)$ 及均值定理即可互换。这里负号站集合可以依赖整张图样，$w$ 不随 $A_X,A_Y$ 变。

## 环带权

每个非空 $A_r$ 独立取[硬翻稿 (2)](flip.md)的权 $w|_{A_r}$。有
$$
          c C(A_r)\le |w|_{A_r}\le C' C(A_r).
$$
这里 $|w|_{A_r}=\sum_{i\in A_r}w_i$，上盖由[三次容量](../capacity.md)在缩放固定常数后使用。由二点的定倍比较即得 $L\asymp U_j(A)$。

合并各环后，对每个 $0\le u\le w$ 仍有
$$
              \mathcal E(u)\le C|u| .                             \tag{2}
$$
这是因为三元组的最大、最小半径层号差至多一时，可由相邻两环各自的能量上盖。具体地，用
$$
     \mathcal E(v)\asymp
       \sum_{l=1,2,4,\ldots} q_l\sum_{B\in\mathcal P_l}v(B)^3 ,
$$
$\mathcal P_l$ 为固定网格的边长 $l$ 立方剖分。右侧上盖于左侧固定倍由立方内部直径和二幂求和得到。反向把直径至多 $l$ 的三元组放入相邻立方，应用三次幂凸性及有界重叠。这也说明 $\mathcal E(v+w)\le C(\mathcal E(v)+\mathcal E(w))$。对所跨层号差至少二的三元组，直径至少为最大半径层 $r$ 的一半，故贡献至多为
$$
       C\sum_r q_r\Big(\sum_{s\le r}|u|_{A_s}\Big)^3
          \le C'\sum_r q_r |u|_{A_r}^3
          \le C''\sum_r\mathcal E(u\mathbf1_{A_r}).
$$
中间一项对 $q_r^{1/3}$ 使用滑动几何衰减及离散卷积不等式，末项用环内直径上盖。由各环子权界即得 (2)。

现在只保留 $w'=w\mathbf1_{A_X}$。按[硬翻稿 (4)–(5)](flip.md)删去 $S\setminus\{j\}$，对余图加所给符号的诱导场，取邻站增量 $v=\sum_i w_i'v^{(i)}$。由 (2)，首根倒数仍有统一上盖。线性项下盖为 $c\zeta\sum_i G(i,j)w_i'$。二阶余量中的 $\sum_z v_z G(j,z)$ 至多为 $C\sum_i G(i,j)w_i'$，因为各站只移到邻点。取足够小固定步长再用单调性做完全部 $A_X$ 的硬翻，便得 (1) 第一行。自由耗尽时只涉及每一固定张图样的条件均值。

## 细层上盖

给定其余任意共同符号时，$m_{kj}$ 的增量至多为仅将 $kA$ 全钉正后的磁化的两倍，用[实场差比较](../../box/posterior.md)。按 GHS 分环。将每个 $A_r$ 分成固定数目直径不超过 $r/D$ 的块，$D$ 充分大固定。每一块 $E$ 在细层钉正后对 $kj$ 的磁化至多为
$$
                    C q_{kr} C(kE),
$$
由[完整环带 (3)](../../higher/corridor.md)及点到点的定倍比较。单站时直接用二点。由于 $C(kE)\le C(kA_r)\le C' k^b C(A_r)$，见[三次容量 (7)](../capacity.md)，而 $q_{kr}\le C k^{-2a}q_r$，逐环相加得到第二行。
