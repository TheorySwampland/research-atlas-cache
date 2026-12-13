# 半面移动一格的单位长向量系数

取[双奇秩一 (2)](displacement-sector.md)、[相邻段 (1)–(2)](rod-linear.md)和[精确幂 (1)](displacement-power.md)。仍以 $y$ 为镜反射方向，沿线高度为 $z$，$V(z)$ 是上、下横键差的一半。记 $W_{[1,n]}$ 为下方横键连续 $n$ 层全翻的归一权。则存在**只依赖此格模型和 $V$ 单位**的 $a>0$，使 $\mu$ 上的投影满足
$$
   \boxed{\qquad
      \left\|E_\mu\left[W_{[1,n]}^o-a\sum_{j=1}^n V(j)
                                 \mid\mathcal A_R\right]\right\|_\infty
                             =o(1/R)
                           \quad(n\asymp R).
        \qquad}                                                             \tag{1}
$$
$\mathcal A_R$ 是距该段及镜像至少 $cR$ 的任意自旋记录。上标 $o$ 是横镜奇部。位置可沿轴平移。先证明系数存在并得到 (1)，正性在末节由整线比较给出。

## 一份局部向量的远端系数

取标准远窗 $G_L$，用[向量配对 (3)](displacement-sector.md)的两枚分离、折叠上半空间的 $T,S$ 磁平均之积除以 $q_L$，可取平滑紧支模板，位于距中心 $\asymp L$ 的环带。可取 $T,S$ 交换的两项之和。则 $E[V(0)G_L]\asymp L^{-2}$。对全局翻号偶、横镜奇的局部 $f$，支在半径 $u$ 内，定义
$$
                  \ell(f)=\lim_{L\to\infty}
                                     \frac{E[f G_L]}{E[V(0)G_L]} .
$$
若在半径 $8u$ 外投影的范数至多 $b$，则
$$
 \begin{aligned}
    |\ell(f)|&\le C b u^2,\qquad \ell(V(0))=1,\\
   \|E[f-\ell(f)V(0)\mid{\rm out}_l]\|_\infty
                           &\le C b (u/l)^{2+\zeta}\quad (l\gg u).
 \end{aligned}                                                               \tag{2}
$$
确实在半径 $l$ 处同时投影 $f$、$V(0)$，二者范数至多 $C b (u/l)^2,C/l^2$。以相应上盖归一后距同一条直线至多 $C(u/l)^\zeta$，由[秩一 (2)](displacement-sector.md)及一次末端平滑。对任何 $L\gg l$ 的 $G_L$，先向内投至半径 $l$，其二次范数至多 $C(l/L)^2$，由反向传递。它与归一后的 $V(0)$ 投影配对至少 $c(l/L)^2$。故所有这样的比值与沿同一直线的坐标比相差至多 $Cbu^2(u/l)^\zeta$，得到 Cauchy 性和 (2)。在此处可先选一枚与 $l$ 可比的等比层，再过一步平滑。$u$ 有界时适当扩大固定起点。

平移不改变 $\ell$。沿轴平移固定整数 $z$ 后，可将位移移给远窗，$\|G_L(\cdot-z)-G_L\|_2\le C|z|/L$，由模板光滑及[有号矩比较 (3)](signed-even.md)。与 $f$ 配对前仍可投到其外侧一枚半径 $c L$ 的层，保留 $O_f(L^{-2})$ 因子。故分母换算后误差趋零。横向另一个分量按四分之一旋转确定。

## 加法误差

令 $a_n=\ell(W_{[1,n]}^o)$。由[线性费用 (1)–(2)](rod-linear.md)、(2) 和平移不变性，
$$
         |a_n|\le C n,\qquad
       |a_{m+n}-a_m-a_n|\le C(m+n)^{1-\epsilon'} .                           \tag{3}
$$
这里 $m,n$ 可任意，取 $u$ 为合并长度即可。故 $a_n/n\to a$ 且 $|a_n-na|\le C n^{1-\epsilon'}$。具体地对每个 $n$，$a_{2^j n}/2^j$ 的相邻差至多 $C n^{1-\epsilon'}2^{-j\epsilon'}$，极限作为整数 $n$ 的函数由 (3) 严格可加，必为 $na$。单凭此步没有判定 $a$ 非零。

把长度 $n\asymp R$ 的段分为几乎等长的块，长度 $l\asymp R^{1/2}$，在块上用 (2) 于
$$
                       f=W_{\rm block}^o-a\sum_{j\in{\rm block}} V(j).
$$
$8l$ 外投影至多 $C/l$，$|\ell(f)|\le C l^{1-\epsilon'}$，故与 $\mathcal A_R$ 的费用至多
$$
                   C R^{-2}l\big[(l/R)^\zeta+l^{-\epsilon'}\big] .
$$
逐个块合并为平衡二分树。每个总长 $h$ 的节点按[相邻分界 (2)](rod-linear.md)付 $C h^{-1-\epsilon'}$，传到最终外域再付 $C(h/R)^2$。当 $h$ 与 $R$ 可比直接用该稿的近外域版本。长度 $h$ 一档有 $O(R/h)$ 个节点，二幂求和给 $C R^{-1}l^{-\epsilon'}$。这证明 (1)，甚至有固定的正幂误差。

## 平移方向和正性

取任一全局偶、横镜奇、支在距线至少 $cR$ 且半径至多 $C R$ 的有界 $F$，$\|F\|_\infty\le1$。对 $|z|\le A R$ 的全翻段用 (1)。两侧尾分别由[无限段 (1)](rod-infinite.md)和 $|\langle V(j)F\rangle|\le C/(R+|j|)^2$ 控制，先固定大 $A$ 再送无穷，得到
$$
          E_{\rm full} F
                       =a\sum_{j\in\mathbb Z} E_\mu[V(j) F]+o(1/R).
                                                                             \tag{4}
$$
误差在所述测试类一致。用[一格平移 (2)–(4)](displacement-power.md)中的 $F_h$，先作共同有界投影。其与每枚 $V(j)$ 的配对非负，来自双域的非负 Fourier 展开。又全翻在 $R\le h\le2R$ 时至少为 $c R p(R)\ge c'/R$，而和至多 $C/R$。故 $a>0$。本页对真实有限强度的整线平移给出线性首项，未把一枚凸起的系数假定为整段的单位长系数。
