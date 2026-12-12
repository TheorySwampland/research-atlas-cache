# 迹窗衰减可积就选择整场

用[迹窗稿 (7)](window.md) 的 $b(R)$。本页假定对所有充分大实数 $R$ 有
$$
                       b(R)\le C(\log R)^{-3}.                      \tag{1}
$$
下面证明当该稿的 $A_*$ 固定充分大时，(1) 推出固定正探针方差归一的完整场律唯一性。无需预设切线有尺度律。采用[有号图样奇投影 (2)](../../../20261211-tangent-uniqueness/higher/signed.md)，以 $\zeta>0$ 表其余项幂，必要时减小使 $\zeta<1$。为避免与该稿的系数冲突，以 $\mathscr L$ 表原格奇泛函，$\mathscr L(\sigma_i)=1$。

## 目标微分式

写 $g=g_{\lfloor R\rfloor}$，$t=\log R$，并置
$$
    X_R(f)=\frac1{R^3g}\sum_i f(i/R)\sigma_i,\qquad
    C_R(\mathbf f)=E\prod_{j=1}^n X_R(f_j) .
$$
这一页取任意固定 $n\ge2$ 枚支撑彼此分离的实紧支光滑窗。以 $\mathcal D C_R$ 表用 $-3f_j-x\cdot\nabla f_j$ 逐个替换一窗并求和，恰为固定 $g$ 时对 $\log R$ 的导数。将证有同一个实数 $q_R$ 与阶数、位置、窗形均无关，使
$$
      \boxed{\qquad
      \mathcal D C_R(\mathbf f)=n q_R C_R(\mathbf f)
                              +O_{\mathbf f}(t^{-2}) .\qquad}        \tag{2}
$$
$g$ 不必可微。事实上最后取任意两枚非负分离窗 $u,v$ 各非零，令 $B_R=C_R(u,v)$。固定倍二点比较及严格滑动幂给 $c\le B_R\le C$。在 $C_R(\mathbf f)B_R^{-n/2}$ 中 $g$ 已精确约掉，故它在全部 $R$ 上光滑，导数中的 $q_R$ 也精确约掉。由 (2) 导数绝对可积，得每一份这样的比值收敛。

## 参数与磁窗

令 $\eta$ 如迹窗稿，固定 $d,b,A_*$ 依次足够大，使
$$
     2\alpha d>4,\qquad b\eta>5,\qquad
     (A_*-b)\zeta > b(3+\gamma)+6,\qquad A_*\eta>5 .
$$
取
$$
      L=t^d,\quad s=s_R,\quad h=s/R\asymp t^{-A_*},\quad
          \ell=h t^b,\quad M=t^{b/2}.                              \tag{3}
$$
以下任意负对数幂的误差只需选择超过这些预定指数之和的固定大幂。半径取整不改变固定比较。

令 $\rho_s$ 为以零为心、半宽 $s$ 的均匀格点概率。用
$$
     \widetilde f_j(x)=\sum_a \rho_s(a) f_j(x-a/R),\qquad
     P_p=g^{-1}\sum_i\rho_s(i-p)\sigma_i
$$
作平滑。$\|\widetilde f_j-f_j\|_{C^k}\le C_{k,f_j}h$，并有精确式 $X_R(\widetilde f_j)=R^{-3}\sum_p f_j(p/R)P_p$。对 $Y_s$ 也用相同线性组合，以 $\widehat P_p$ 表带报告噪声的版本。令 $F=\prod_j \widehat X_R(\widetilde f_j)$。各支撑仍分离，各固定阶范数有界，由 Wick 和噪声二阶矩得到。单一 $\widehat P_p$ 各固定阶范数至多 $C g_s/g$。注意一开始就在待微分的测试中作平滑，只需付 $\mathcal D C_R$ 的 $O(h)$ 误差。若先把微分展开成大量单元再逐个平滑，误差就没有这个保证。

## 原格精确微分与截断

取光滑径向 $\chi$ 在单位球为一、二倍球外为零，另取 $\chi_0$ 在半径 $1/2$ 球为一、单位球外为零。真实格站速度为 $V(i)=i\chi(i/(LR))$，分数稿的速度为 $V(i)/s$。取 $D$ 为半宽 $4LR$ 的立方，模型用精度 $s$。精确有
$$
       \mathcal D C_R(\mathbf f)=E[S_D(V/s) F]+O_{\mathbf f}(h+R^{-2}) .
$$
事实上对每个信号分别用 $V(i)\cdot\nabla^{\rm c}\sigma_i$ 替换，支撑分离保证不同窗间白噪声无配对。分部求和将中心差商移到 $i f(i/R)$，在固定支撑上是 $-3f-x\cdot\nabla f$ 加 $O(R^{-2})$，用统一二阶半范数和磁矩上盖即可。

在整域依顺序逐格把独立假噪声换成真报告，对网格偏移平均。纯假读数与 $F$ 独立，故可将每个单元中心化。支撑的固定余量外和贴 $D$ 边界的格，按速度片与被改格之间的屏蔽，费用为任意负 $t$ 幂。对内格，在 $i=z+su$ 写
$$
 \frac{V(z+su)}s=\frac{V(z)}s+H(z/(LR))u
                      +\frac s{LR} Q_z(u)+O_{C^1_{\rm pol}}((s/(LR))^2),
 \qquad H(w)=D_w(w\chi(w)).
$$
$Q_z$ 是有一致系数界的齐次二次向量多项式，余项及一阶导数由所示误差乘 $C(1+|u|)^3$ 上盖。中心平移项由[有限格稿 (2)](finite.md)消去。$O((L/h)^3)$ 枚格及速度的 $O(L/h)$ 因子都只花固定对数幂。将所有单元截到 $Ms$，同样只用该稿的任意幂尾部。在 $|z|<LR/2$ 可直接用精确仿射速度，因截断后报告和其中心差商都在此仿射区内。

在其余中心，测试 $F$ 与格块之间至少相隔 $cLR$。积分独立噪声后，$F$ 可直接换成原磁积。$Q_z$ 的分数单元翻号偶、空间中心反演奇，故配对上盖为 $C(h/L)^{1+2\alpha}$。这里及以下都对同心二幂截断差用[镜面增益](../../fold/vector.md)及有限格稿的任意幂尾部。余项用普通偶界。乘回显式幂，并记入 $(L/h)^3$ 的格数，总误差 $O((h/L)^\eta)$。矩阵 $H-\chi_0 I$ 支在远环带上，将其分成固定多片，半宽为 $c'LR$。用[迹窗稿 (6)](window.md) 的两式知每片在四倍盒外的条件均值有常数上盖，截断费用选 $N$ 足够大。按最近邻 Markov 性它可由四倍盒边界函数替换。此代表翻号偶且中心化，与全部固定支撑磁窗的协方差由偶混合至多 $C_{\mathbf f}L^{-2\alpha}$。故
$$
   \mathcal D C_R(\mathbf f)=s^{-3}\sum_z\chi_0(z/(LR))\,
                      E[J^s_{z,M}(I) F]+O_{\mathbf f}(t^{-3}).        \tag{4}
$$
式中真报告噪声尚未积分。近处不能先以 $E_WJ$ 代替 $J$。

## 局部接触只留一个磁系数

把 $F$ 换成各组 $\prod_j\widehat P_{p_j}$ 的确定线性组合。系数绝对值总和有固定上界，$p_j/R$ 在固定紧集内彼此相距至少固定 $c>0$。在这样的一组中取以各 $p_j$ 为中心、权 $\chi((z-p_j)/(\ell R))$ 的近区。每个近区位于 $\chi_0=1$ 处，彼此分开。设
$$
     U_p=s^{-3}\sum_z\chi((z-p)/(\ell R))\,
                   E_W[J^s_{z,M}(I)\widehat P_p],\qquad
                q_R=g\,\mathscr L(U_0).
$$
它是平移同一模板，仅读距 $p$ 至多 $C\ell R$ 的自旋，翻号奇。有限格单元二阶界及 $\widehat P_p$ 的二阶界给
$$
   E|U_p|\le C t^{3b}g_s/g,\qquad
            |q_R|\le C t^{3b}g_s/g_{\lfloor\ell R\rfloor}
                         \le C t^{b(3+\gamma)} .                    \tag{5}
$$
其它 $P_{p_k}$ 可先在各自半宽 $c'R$ 的盒上投影。给定盒外每个条件均值绝对值至多常数，盒子和近区分离，故这样替换精确。由奇投影、$\mathscr L(P_p)=1/g$ 及 (5)，
$$
 \left|E\left[(U_{p_j}-q_R P_{p_j})\prod_{k\ne j}P_{p_k}\right]\right|
        \le C_{\mathbf f} t^{b(3+\gamma)}(\ell^\zeta+h^\zeta) .
$$
具体先分别对 $U_{p_j}$ 和 $P_{p_j}$ 用半宽 $C\ell R$ 和 $Cs$ 的比较，首项相同，余项中的 $g/g_{\lfloor\ell R\rfloor}$ 和 $g/g_s$ 抵消相应的磁放大。其余窗上的报告噪声在这部分都独立。故近区合计为 $nq_R C_R(\widetilde{\mathbf f})$ 加 $O_{\mathbf f}(t^{-3})$。由 (5)，把它改回原窗只付 $O_{\mathbf f}(h t^{b(3+\gamma)})$。

## 远区按与最近磁窗的距离分片

余下的中心权为 $\chi_0(z/(LR))-\sum_j\chi((z-p_j)/(\ell R))$。它离全部磁端至少 $\ell R$。因 $Ms/(\ell R)=t^{-b/2}$，先积全部噪声得到 $E_W J$ 和原磁积。按距最近一端的距离分二幂层，记物理尺度为 $u$，$\ell\lesssim u\lesssim L$。每层用 $O_{\mathbf f}(1)$ 枚半宽 $r=c' uR$ 的片，其四倍盒仍与所有磁端有 $c'uR$ 余量。每片中心取最近格站，窗在本片单位的 $C^m$ 范数有一致上界。具体可先在各磁端半径 $c/10$ 内用径向二幂分割，外部有界区取固定覆盖，更远用以零为心的二幂分割。每个单位环带再作有限光滑分割。只有 $O_{\mathbf f}(\log t)$ 个层。

各片在四倍盒外的条件均值 $Z$ 由 (1) 及迹窗稿 (6) 在二次范数下上盖为
$$
       C_{\mathbf f}\left[(\log r)^{-3}+(s/r)^\eta
             +(\log r)^{-A_*\eta}+(\log r)^{-5}+(r/s)^3 M^{-N}\right]
                              \le C'_{\mathbf f}t^{-3} .             \tag{6}
$$
这里 $\log r=t+O(\log t)$，$s/r\le C t^{-b}$，$r/s$ 至多为另一固定对数幂。$Z$ 中心化、翻号偶，只读四倍盒边界。$u$ 有固定正下界时，将每个磁端先投影到半宽 $c''R$ 的分离盒面，范数为常数，配对已足够小。

对 $u$ 小的层，先将最近的磁端 $P_p$ 投影到半宽 $c'' uR$ 盒面，得到奇函数 $A$，$\|A\|_\infty\le C g_{\lfloor uR\rfloor}/g$。其余磁端仍先投影到各自的固定比例 $R$ 盒面。所有这些盒和四倍片盒彼此分开，条件替换可以同时进行。此时 $ZA$ 是 $\le C uR$ 盒内的奇函数，对其它端用一般混合再获 $C g/g_{\lfloor uR\rfloor}$。这正好抵消近端放大，故每片仍只付 $C_{\mathbf f} t^{-3}$。总远区费用为 $O_{\mathbf f}(t^{-3}\log t)$。结合 (4)、(5) 即证 (2)。

## 从分离窗回到整场

由 (2) 后的归一化论证，按 $B_R$ 的平方根换单位后，所有分离窗混合矩在全实网格上收敛。这一单位与固定参考探针的实际标准差可比。任意两条极限在对角外的矩分布因此相同，因这些窗的乘积张成对角外稠密测试。固定阶矩由 Wick 及 $C|x-y|^{-2\gamma}$ 的局部可积包络无对角质量，故全矩分布相同。再由统一二阶半范数截断到 Schwartz 测试，指数矩使有限维律由矩决定。于是紧性给出整场同一律。最后按给定正探针的标准差换算，其方差极限严格正，得到 Comparator C 的场律及混合矩部分。
