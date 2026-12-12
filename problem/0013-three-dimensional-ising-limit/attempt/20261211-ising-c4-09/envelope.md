# 保留线性项系数的局部磁化变分界

本端 ising-c4-09。用 [磁化环带稿](annulus.md)、[首根上盖](radius.md)、[t13w 对偶稿 (1) 原格版本](../20261211-scale-rigidity/capacity/dual.md) 与 [t13s 四点稿](../20261211-tangent-uniqueness/paper/pointwise.tex) 的工作输入。这里给出 [磁化环带稿 (5)](annulus.md) 在一段**全形状、全强度**参数内的无常数损失版本。新增步骤已经本端独立重读，所引上游长链保留候选状态。

## 陈述

$G$ 为题定格的零场二点。三个站 $i,j,k$ 与观测站 $x$ 都允许重复，记
$$
 \begin{aligned}
    T_{G,x}(i,j,k)
      &=\min\{G(x,i)G(j,k),G(x,j)G(i,k),G(x,k)G(i,j)\},\\
    T_{G,x}(\nu)
      &=\sum_{i,j,k}T_{G,x}(i,j,k)\nu_i\nu_j\nu_k,\qquad
    L_{G,x}(\nu)=\sum_i G(x,i)\nu_i .
 \end{aligned}
$$
对任意非负有限支撑实场 $h$ 有
$$
 \boxed{\displaystyle
   \sup_{0\le\nu\le h}\{L_{G,x}(\nu)-C T_{G,x}(\nu)\}
        \ \le\ m_h(x)\ \le\
   \sup_{0\le\nu\le h}\{L_{G,x}(\nu)-c T_{G,x}(\nu)\} ,}            \tag{1}
$$
其中 $0<c\le C<\infty$ 为模型常数，$C=1/3$ 可用。两边一次项都用**真实二点且系数恰为一**。常数损失只在三次惩罚项。

对任一实际磁切线 $X$ 的任意正常数倍，同式用径向二点 $K_X$ 代替 $G$，原格求和换成体积分，$h$ 为光滑紧支非负窗，$0\le\nu\le h$ 为可测密度，$m_h^X$ 为带场磁化密度。精确比较如下。给定这样的 $X,Y$，假设
$$
      k=\sup_{r>0} K_X(r)/K_Y(r)<\infty,\qquad
      l=\sup_{r>0} K_Y(r)/K_X(r)<\infty .
$$
则对任意 $0<t\le \sqrt{c/(C k l^2)}$，
$$
 \boxed{\displaystyle
             \sup_{h,f}
               \frac{E_h^X X(f)}{E_{t h}^Y Y(f)}=\frac{k}{t}.}       \tag{2}
$$
输入 $h$ 与输出 $f$ 各为非负非零光滑紧支体窗，支撑可交叠。$E_h^X$ 表由 $\exp X(h)$ 作实指数倾斜。小的是两份场的**剂量比**，不限制 $h$ 的大小。任一实际切线同其固定倍率伸缩自动具备两个有限常数。

## 下盖

在 [环带稿 (2)](annulus.md) 用 $\nu\le h$、$t=1$，再用 $-\kappa_4(x,i,j,k)\le2T_{G,x}(i,j,k)$ 和 FKG 即得。

## 将三次惩罚定位到一层

沿用 [环带稿](annulus.md) 的 $B_j(x),q_j,g_j$ 与三点直径能量 $\mathcal E$。以 $\nu_j$ 表 $\nu$ 的该层限制，$a_j=|\nu_j|$。有
$$
                       T_{G,x}(\nu)
                              \le C_0\sum_j q_j\mathcal E(\nu_j).   \tag{3}
$$
若三个层号的最大最小差不超过一，按直径对配对，并用 $\mathcal E(\nu_j+\nu_{j+1})\le C_1(\mathcal E(\nu_j)+\mathcal E(\nu_{j+1}))$，见环带稿。否则按 $i\le j\le k$ 排序，三点核上盖为 $C_1 q_j q_k$。置 $z_j=q_j^{2/3} a_j$，滑动幂给
$$
 \sum_{i\le j\le k} a_i a_j a_k q_j q_k
     =\sum_{i\le j\le k} z_i z_j z_k
                  (q_j q_k/q_i^2)^{1/3}
     \le C_2\sum_j z_j^3 .
$$
确实令差为 $j-i$ 和 $k-j$，权按两差几何可和，每个固定差的乘积和由 Hölder 上盖为 $\sum z_j^3$。再用 $\mathcal E(\nu_j)\ge c_1 q_j a_j^3$，即得 (3)。

## 一层内的损失下盖

对非负 $w$ 支于 $B_j(x)$，设其[首根倒数](radius.md)为 $F(w)$，则
$$
 \boxed{\displaystyle
       L_{G,x}(w)-m_w(x)
            \ge \frac{c_2 q_j\,\mathcal E(w)}{1+F(w)^2}.}           \tag{4}
$$

先说明四点下界。若 $i_1,i_2,i_3$ 在该层，令 $R$ 为三点最大范数直径与一的较大者。则
$$
           -\kappa_4(x,i_1,i_2,i_3)
                      \ge c_3 q_j G(R e_1).                       \tag{5}
$$
当 $R\ge 2^j/16$，四点直径至多 $C_3 R$，用 [固定四点稿](../20261211-tangent-uniqueness/paper/pointwise.tex) 的两侧同尺度结论即可。小直径时使用该稿的 pointvisit 式及随后一行，取以 $i_1$ 为中心、半径 $3R$ 至 $4R$ 的环。三腿与 $G(R e_1)$ 可比，余腿与 $q_j$ 可比。记 $q=G(R e_1)$，该式左端至少 $c R^3 q^3 q_j$，右端至多
$$
    C\sqrt{-\kappa_4}\sqrt{R^3 q^3 q_j B_{8R}} .
$$
此处 $B_{8R}$ 为平方泡，按 [全尺度上盖](../20261211-tangent-uniqueness/higher/bootstrap.md) 至多 $C R^3 q^2$。推得 (5)。同一步在 [三标稿 (1)](../20261211-tangent-uniqueness/rigidity/vertex.md) 后用于送远之前。重合标亦可从 $-\kappa_4(i,i,a,b)=2G(i,a)G(i,b)$ 直接核对。

最后，原格磁化沿 $t w$ 有表示 $m_{t w}(x)=\int t(1+\lambda t^2)^{-1}\rho(d\lambda)$，$\rho$ 非负，支在 $[0,F(w)^2]$。用 [正实部稿 (2)](../20261211-conformal-locality/choice/magnetic/odd.md) 的单站版本，或有限图表示后传极限。故
$$
      L_{G,x}(w)-m_w(x)
          =\int\frac{\lambda}{1+\lambda}\rho(d\lambda)
          \ge\frac{-\kappa_4(\sigma_x,\sigma(w),\sigma(w),\sigma(w))}
                   {6(1+F(w)^2)} .
$$
代入 (5) 得 (4)。

## 为线性项分配权重

对原来的 $h$，置
$$
      b_i=\int_0^1\frac{\Gamma_{x i}(s h)}{G(x,i)}\,ds,\qquad
      a_i=h_i b_i,\qquad d_i=1-b_i.
$$
以下下标 $i$ 指单站，层限制改记为 $a|_{B_j}$。由 GHS 及 FKG，$0\le b_i\le1$。沿场积分有 $m_h(x)=L_{G,x}(a)$，且每个站集 $E$ 有
$$
                \sum_{i\in E}G(x,i)a_i\le m_{h{\bf1}_E}(x) .       \tag{6}
$$
因为只保留 $E$ 内的非负场，各相关导数不减。

会用到对**每个环带的任意子权** $0\le u\le a|_{B_j}$ 的统一上盖
$$
                     \mathcal E(u)\le C_4 |u|,\qquad F(u)\le C_4 .  \tag{7}
$$
确实，对于任意有限站集 $D$，以 $E=D\cap B_j$ 代入 (6)。$G(x,i)\asymp q_j$ 在该层成立。由 [环带稿 (1)](annulus.md)，
$$
       |u{\bf1}_D|\le C_5 Q(h{\bf1}_E)
                            \le C_5 Q(+\infty\,{\bf1}_D).
$$
故 [t13w 对偶稿原格式 (1)](../20261211-scale-rigidity/capacity/dual.md) 的比值 $L(u)$ 一致有界。用该式的 $B(u)\lesssim L(u)$ 及 [有限图首根上盖](radius.md) 的耗尽版即得 (7)。这里没有用 (1) 本页待证的上盖。

每个 $B_j$ 内分开 $H_j=\{i\in B_j:d_i>1/2\}$ 和 $W_j=B_j\setminus H_j$。在 $H_j$ 上由 (7)，
$$
      q_j\mathcal E(a{\bf1}_{H_j})
                           \le C_6 \sum_{i\in H_j}G(x,i)d_i a_i .
$$
在 $W_j$ 上 $h\le2a$，由 (7) 得 $F(h{\bf1}_{W_j})\le2C_4$。对 $w=h{\bf1}_{W_j}$ 用 (4)、(6)，
$$
 \begin{aligned}
 q_j\mathcal E(a{\bf1}_{W_j})
 &\le C_7(L_{G,x}(w)-m_w(x))
       \le C_7\sum_{i\in W_j}G(x,i)d_i h_i\\
 &\le 2 C_7\sum_{i\in W_j}G(x,i)d_i a_i .
 \end{aligned}
$$
合并两部，代入 (3)，得到
$$
                       T_{G,x}(a)\le C_8 L_{G,x}(d a).             \tag{8}
$$
最后取 $\nu_i=(1+d_i)a_i=(1-d_i^2)h_i\le h_i$。它至多为 $2a$，且
$$
         L_{G,x}(\nu)-m_h(x)=L_{G,x}(d a)
                                 \ge(8 C_8)^{-1}T_{G,x}(\nu).
$$
这证明 (1)，并给出一份显式可行权。

## 传递与精确比

沿任意取得 $X$ 的格宽分母列 $s\to\infty$，用 $h_i^{(s)}=u_s\int_{\text{胞 }i}h$。在 $x_s/s\to x$ 时将原格 (1) 乘 $u_s$，$v^{(s)}\le h^{(s)}$ 换成质量 $v_i^{(s)}/u_s$ 放在 $i/s$ 的测度。此时一次项用真实核 $u_s^2G$，三次项用该真实核两两乘积的最小值。对任意一列这样的子权，取弱极限后得到 $0\le\nu\le h\,dx$。三次项在分离处一致收敛，非负性给下极限。一次项的近对角由滑动幂和有界密度的统一球质量控制，半径 $\delta$ 内的积分至多 $C_{h,X}(\delta+s^{-1})^{3-2b}$，因此一次项收敛。故上盖传到极限时保留一次项的精确系数。

下盖用任何给定的 $\nu\le h\,dx$ 作格胞积分。三次项也收敛，因为任一固定配对积的两因子落在互不相交的变量组上，逐因子的近对角部分可用上述界。三个配对积取最小时可先同时截断每个二点因子，再用三个配对积的截断损失和作上盖。若 $x_s$ 只按格胞取整，$u_s m_{h^{(s)}}(x_s)$ 作为空间函数在紧集上一致有界，整格平移模由 DSS 比较到 $u_s^2 G$ 对 $h$ 的平移差绝对值作用，故渐近等度连续。其弱极限是磁化密度，得到连续代表及所述逐点结论。

现在逐项用
$$
             L_{K_X,x}\le k L_{K_Y,x},\qquad
             T_{K_Y,x}\le l^2 T_{K_X,x}.
$$
对 $0\le\nu\le h$ 有
$$
 \begin{aligned}
  \frac{t}{k}(L_{K_X,x}(\nu)-c T_{K_X,x}(\nu))
   &\le L_{K_Y,x}(t\nu)- C T_{K_Y,x}(t\nu)
                                \qquad (C k l^2 t^2\le c).
 \end{aligned}
$$
取上确界并用两边 (1)，即 $t m_h^X(x)\le k m_{t h}^Y(x)$。用非负 $f$ 积分得 (2) 的上盖。先把 $h$ 的强度送零，再把两个概率窗收缩到距离 $r$ 的两个点，得 $K_X(r)/(t K_Y(r))$ 下盖。取上确界即证 (2)。

这一步只消去了充分小剂量比下的常数损失。尚未证明同剂量或某个规范化临界剂量比下能取同样的线性项常数，也未证明 C。
