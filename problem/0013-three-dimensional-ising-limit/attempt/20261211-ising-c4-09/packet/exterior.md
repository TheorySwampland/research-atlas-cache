# 一站的局部外损失及可累加误差

Lacia，ising-09。用[切口 (1)–(4)](cut.md)、[窗口 (2)、(5)](window.md)、[核幂模 (1)–(2)](kernel.md)及其候选前提，量化[外部二次式 (3)](../cosine/exterior.md)和[停胞 (3)](../cosine/stopping.md)。以下为原格候选推导。末节只说明误差的可累加范围，尚须另证实际递归满足所述条件。

## 局部二次式

取[切口稿的范围](cut.md#范围)。三维最近邻精确临界零场无限自由格，$h\ge0$ 有限支撑 $H$、站距至少 $L\ge1$。在 $i\in H$、$r\ge L$ 处记
$$
   U_i(s)=g(s)Q(h\mathbf1_{B_s(i)}),\qquad
   \tau=T_i(r)=\sum_{j\ge0}U_i(2^jr)^2,\qquad
   e=\sup_{s\ge r}U_i(s).
$$
这里 $g(s)^2=G(0,\lfloor s\rfloor e_1)$，距离取最大范数。只要求全表 $\sup_{y\in H,s\ge L}U_y(s)\le e_0$ 充分小及 $\tau\le1$。对任意 $0\le u\le h$ 及其自身的[分配](../cosine/packet.md) $\mu=\mu_u$，令
$$
          R_i(r;\mu)=\tfrac12
            \sum_{\max(|y-i|,|z-i|)\ge r}\rho(i,y,z)\mu(y)\mu(z).
$$
存在模型常数 $C,c>0$，使得
$$
   \boxed{\quad
    \left|\log\frac{b_i(u\mathbf1_{B_r(i)})}{b_i(u)}
                         -R_i(r;\mu)\right|\le C(\tau^2+e^c).
      \quad}                                                       \tag{1}
$$
$T_i(L)$ 可无界，$e_0$ 固定。梯度比按[切口稿](cut.md)可取硬钉极限，或直接用 $\partial_{p_i}Q$，$p_i=\tanh u_i$。右侧的 $\tau,e$ 可以一直用 $h$ 计算。

### 先读外表

由[深层前缀 (4)](cut.md)，只需把 $L_i(w)=1-b_i(w)$ 与 $R_i(r;\mu)$ 比较，其中 $w=u\mathbf1_{B_r(i)^c}$。取随机 $a$ 在 $[r,2r]$ 均匀，选以 $i$ 为心的 $[2^ja,2^{j+1}a)$ 各环，$j\ge0$，负环补空。把 $w$ 限制于这些环的并，删去的一层只使 $L_i$ 改变 $O(e^2)$，由[逐层删减 (4)](../cosine/ledger.md)。此后环场记为 $w_j$，其 $t_j=g(2^ja)Q(w_j)$ 满足
$$
          \sup_j t_j\le Ce,\qquad S=\sum_jt_j^2\le C\tau .
$$
因为每层可用 $U_i(2^{j+2}r)$ 的固定倍上盖。取 $K=\max(4,\lfloor\lambda\log_2(1/e)\rfloor)$，$\lambda>0$ 充分小固定。由[窗口 (2)](window.md)，$L_i(w)$ 与 $2D_{2K}^{R}-D_K^{R}$ 相差至多 $C(e^2+\tau^2+e^c\tau)$，其中各项使用相应窗口内重算的磁荷分配。

### 整表分配的替换

对任一站 $y$ 写 $R_y=|y-i|$。只需看 $R_y\ge r$。令
$$
        \zeta_y=\min\left(1,\inf_{n\ge0}|R_y-2^n a|/R_y\right).
$$
当 $0<v<1/2$ 时，仅有固定个数的 $n$ 可能使 $2^na$ 落到 $[(1-v)R_y,(1+v)R_y]$，每个事件概率至多 $Cv$。故 $\Pr(\zeta_y\le v)\le Cv$，特别 $E_a\zeta_y^{-1/4}\le C$。此概率同时覆盖所有窗口边界，与 $K$ 无关。

任一包含 $y$ 的窗口所含站集写作 $A$。到补表的距离至少 $\zeta_y R_y$，并且至少为 $L$。用[切口 (2)](cut.md)取 $R=R_y,C_0=1$，得到
$$
         0\le\mu_{u_A}(y)-\mu(y)
                 \le C(\tau+e^c)\zeta_y^{-1/8}\mu(y).              \tag{2}
$$
相同式对 $z$ 成立。于是在每枚含 $y,z$ 的窗口中，两种分配乘积的差至多
$$
        C(\tau+e^c)\zeta_y^{-1/8}\zeta_z^{-1/8}\mu(y)\mu(z).
$$
对于固定 $a$，一对站至多同入 $m$ 枚宽 $m$ 的窗口，除以 $m$ 后仍有同一上盖。这里先合并窗口再取 $a$ 平均，既不用条件于入窗，也不需独立性。由 Cauchy，两个 $\zeta$ 负幂乘积期望有常数上盖。又 $R_i(r;\mu)\le C\tau$，因为以较远站距所在的二幂层分类，整表 $\mu$ 在球上的质量由该球局部荷上盖。乘核后对所有站对求和，两组窗口的总替换代价至多
$$
                         C(\tau+e^c)\tau .                         \tag{3}
$$

换后[窗口 (5)](window.md)使所得组合与限制于 $R_y,R_z\ge a$ 的整表二次式仅差 $C2^{-\alpha K}\tau$。再补回一站距 $i$ 不足 $a$ 且另一站距 $i$ 至少 $r$ 的所有项。前者质量至多 $Ce/g(r)$，后者按二幂层求和，代价至多 $C e^2\sum_{j\ge0}g(2^jr)/g(r)\le C'e^2$。得到 (1)。整个比较在固定 $i,r$ 上完成，辅助随机 $a$ 不属于下面的停胞网格。

## 逐站停胞式

现在取 $1$-Lipschitz 半径族 $r_i\ge L$，并记 $e_i,\tau_i$ 分别是用 $i,r_i$ 定义的 $e,\tau$，令 $\tau_i\le1$。不要求各 $e_i$ 可比。令 $\mathcal C$ 为 $H$ 的随机分划，$C(i)$ 为含 $i$ 的胞，满足
$$
     C(i)\subset B_{r_i/10}(i),\qquad
     \Pr(d_i\le v r_i)\le C_1v\quad(0<v\le1),
       \qquad d_i=\operatorname{dist}(i,H\setminus C(i)).
$$
例如[停胞 (2)](../cosine/stopping.md)的网格满足此式。常数可依赖 $C_1$。定义
$$
 \begin{split}
    \chi(i,y,z)&=\mathbf1_{\{2\operatorname{diam}(i,y,z)\ge\max(r_i,r_y,r_z)\}},\\
    R_i^\chi(\mu)&=\tfrac12\sum_{y,z}\chi(i,y,z)\rho(i,y,z)\mu(y)\mu(z),\\
    P(\mu)&=\tfrac13\sum_i\mu(i)R_i^\chi(\mu),\qquad
    \eta_i=\tau_i^2+e_i^c .
 \end{split}
$$
对任意确定 $0\le u\le h$，令 $I_i(u)=\log[b_i(u\mathbf1_{C(i)})/b_i(u)]$。则
$$
 \begin{split}
   &0\le R_i^\chi(\mu_u)\le C\tau_i,\qquad
     |R_i^\chi(\mu_u)-R_{i'}^\chi(\mu_u)|\le C e_i^2
                     \quad(i'\in C(i)),                            \tag{4}\\
   &E_{\mathcal C}\left(|I_i(u)-R_i^\chi(\mu_u)|
            +|e^{I_i(u)}-1-R_i^\chi(\mu_u)|\right)\le C\eta_i,     \tag{5}\\
   &E_{\mathcal C}\left|\sum_{C\in\mathcal C}Q(u\mathbf1_C)
                -Q(u)-P(\mu_u)\right|
                               \le C\sum_i\eta_i\mu_u(i).           \tag{6}
 \end{split}
$$
这里 (4) 在每个实现上成立。(5) 可强化为期望内先对所有 $0\le u\le h$ 取上确界，因下述界一致。

确实从球截断改为对称截断，只涉及直径介于 $r_i/2$ 与 $2r_i$ 的项，由球荷上盖共至多 $Ce_i^2$。又有 $e_i^2\le C\tau_i$，故 (4) 首式成立，次式见[核幂模 (2)](kernel.md)。球与胞的梯度比差额在已截至 $B_{r_i}(i)$ 的场上按[切口 (2)](cut.md)至多 $Ce_i^c(1\vee r_i/d_i)^{1/8}$，无 $\tau_i$ 项。球相对整表的梯度比由[切口 (1)](cut.md)有常数上盖，对数为 $O(\tau_i+e_i^c)$ 由 (1)。故指数减一与球对数只差 $O(\eta_i)$。合起来 (5) 左边期望内的被积量逐实现由
$$
                     C\eta_i+C e_i^c(1\vee r_i/d_i)^{1/8}
$$
上盖。按切口尾求期望即得。

对 $su$ 应用 (5)，其中 $0<s\le1$，乘 $u_i b_i(su)=\partial_s\mu_{su}(i)$，积分再求和。因截断对称，$\partial_s P(\mu_{su})=\sum_i R_i^\chi(\mu_{su})\partial_s\mu_{su}(i)$，故得 (6)。硬钉按固定有限表同时截断，利用收敛的分配及有限项传递。

## 可累加的范围

例如以 $a_n=2^nt^3$ 分档，$n\ge0$，若某一条路径在第 $n$ 档内每一步均有 $e_i\le A2^{-n/p}$、$\tau_i\le A2^{-\lambda n}$，且至多 $A2^{\lambda n}$ 步，$p>0$ 固定，$0<\lambda<c/p$，则全部 $\eta_i$ 沿路径之和至多
$$
                   C_A\sum_{n\ge0}
                  \big(2^{-\lambda n}+2^{-(c/p-\lambda)n}\big)<\infty.
$$
若另有每档总 $\tau_i$ 有界，步数上盖仅须用于 $e_i^c$ 部分。式 (5) 的随机切口代价按同一上盖在每步给定过去后仍可用，前提是当前网格满足条件切口尾且当前路径站在抽网格前已确定，或另有对选择偏差的控制。这里未将原表上的活跃点条件直接移入递归子表，也未从上述条件性求和推出[精确三次幂 (H)](../audit/handoff.md)或 Comparator C。
