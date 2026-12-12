# 三枚近标同属一个镜奇类的严格幂损失

ising-max-04（t180），Lacia。采用[同表记录 (1)–(4)](dual.md)、[单圈 (1)–(5)](shell.md) 及其候选输入。这里只处理原格，不假设 C、尺度协变或共形。所有表事件先在关于 $\Pi$ 对称的有限自由盒计算，再用自由耗尽上极限。**未假设未配色表本身已有极限。**

## 估计

给定 $m$ 枚近标 $1,\ldots,m$（$m$ 奇，$m\ge3$）及一枚远标 $o$。它们均在面上方一格。近标水平坐标在半径 $A R$ 的盒内，两两距离至少 $a R$，$a,A>0$ 固定。远标水平坐标 $l e_1$，$l\ge C_A R$。记
$$
                   \mathcal B=G(0,l e_1) g_R^{m-1}.
$$
以全部外标为 $A$ 分量的[未归一权](dual.md#配色)记质量 $w(\cdot)$，分量 $A$ 与几何常数 $A$ 由语境区分。对三个不同近标 $i,j,k$，存在统一 $\zeta>0$ 使
$$
 \boxed{\begin{aligned}
   \limsup_{\rm free} w(i\sim_V j\sim_V k)
           &\le C_{a,A,m}\mathcal B\, R^{-2-\zeta},\\
   \limsup_{\rm free} w(o\sim_V j\sim_V k)
           &\le C_{a,A,m}\mathcal B\, l^{-2} R^{-\zeta}.
 \end{aligned}}                                                     \tag{1}
$$
右侧常数不依赖 $l,R$。允许**另取任何表事件的交集**，例如再要求 $i\sim_U o$。一个镜奇对本身的一般量级上盖分别是 $\mathcal B R^{-2}$ 和 $\mathcal B l^{-2}$。三标同类不能直接添第四个标记，本页改用两种可行配色在同一个近标上的差别。

## 多圈上盖

先在以一个近标为中心的局部坐标中证明。近标在 $e_3$，面内原点是垂足。单层近腿 $H_i$、磁尺度 $m_i$ 按[单圈稿 (1)](shell.md)，下标 $i=S,T$。给第二份副本配常数一，$\ell_i$ 默认先平均该份。置
$$
       F_{S,r}=1-\epsilon Y_r+\epsilon^2 Y_r^2,\qquad
       F_{T,r}=1+\epsilon Y_r+\epsilon^2 Y_r^2 .
$$
二者均非负，且对**同一份记录**逐值有 $F_{S,r}F_{T,r}=1+\epsilon^2Y_r^2+\epsilon^4Y_r^4\ge1$。取足够小的固定 $\epsilon>0$，按单圈稿有
$$
            0\le\ell_i(H_iF_{i,r})\le1-\kappa,\qquad
                       E F_{i,r}\le C,\qquad \kappa>0 .            \tag{2}
$$
这里 $H_i$ 可在任一副本，因 $Y_r$ 对换副本不变。

选固定大整数 $K$，$r_j=r_0 K^j$，$r_0$ 固定充分大。则有 $\vartheta<1$，对 $n\ge1$，
$$
 \left\| E\left[H_i\prod_{j=1}^n F_{i,r_j}
                       \,\middle|\, B_{8r_n}^{\circ\,c}\right]\right\|_\infty
                            \le C m_i(8r_n)\vartheta^n .            \tag{3}
$$
条件给出两份场。证明如下。若 $D$ 支于 $B_s$，对第一份翻号奇、对第二份翻号偶，并分别有近腿的镜奇偶性，则
$$
 \begin{aligned}
    |\ell_i(D)|&\le C E|D|/m_i(s),\\
    \|E[D-\ell_i(D)H_i\mid B_t^{\circ\,c}]\|_\infty
           &\le C (s/t)^\gamma\frac{m_i(t)}{m_i(s)}E|D|,
                         \qquad t\ge C s .                         \tag{4}
 \end{aligned}
$$
第二行先把第二份在给定外部下的内图样概率换回原边际，相对误差 $O((s/t)^\gamma)$ 来自相对混合。误差作为第一份的函数仍有其规定的翻号与镜奇偶性，故传到第一份外部再付 $C m_i(t)/m_i(s)$。主项用普通磁或镜奇投影，普通磁投影以 $\sigma_0$ 为近腿时可换成 $H_S$，因为两者磁荷均为一，差可用同一投影余项。在镜奇扇区直接用 $H_T$。

记 $D_j=H_i\prod_{k=1}^j F_{i,r_k}$，$a_j=\ell_i(D_j)$，$Z_j=E[D_j\mid B_{8r_j}^{\circ\,c}]$，$M_j=\|Z_j\|_\infty/m_i(8r_j)$，$D_0=H_i$。由最近邻分隔，$Z_j$ 只读该壳，$\ell_i(Z_j)=a_j$。将 (4) 用于 $Z_j$，传到 $t=\lfloor r_{j+1}/4\rfloor$，得到
$$
        E[D_j\mid B_t^{\circ\,c}]
              =a_j E[H_i\mid B_t^{\circ\,c}]
                       +O(K^{-\gamma}m_i(t) M_j)
$$
逐值成立。下一圈支撑在此壳外。右乘 $F_{i,r_{j+1}}$ 后读远荷，误差用 (4) 首行和 (2)。投影到下一外壳时，用相对混合使 $E[F_{i,r_{j+1}}\mid B_{8r_{j+1}}^{\circ\,c}]\le C$。若相对混合要求的固定倍数更大，全文将 $8$ 一次改成足够大的固定常数，再取 $K$。因此
$$
        |a_{j+1}|\le(1-\kappa)|a_j|+C K^{-\gamma}M_j,\qquad
             M_{j+1}\le C|a_j|+C K^{-\gamma} M_j .
$$
先选小 $\lambda>0$ 再选大 $K$，则 $|a_j|+\lambda M_j$ 以固定因子 $\vartheta<1$ 收缩。初值由 (1) 的单圈输入给统一上盖。这证明 (3)，没有把不同半径下的记录当作独立。

## 交集

第一行取两种第一位外标 $b=e_i+e_j,\ b'=e_i+e_k$。第二行将 $i$ 换为 $o$。两行都以 $j$ 为局部中心，它在 $b$ 下是 $T$，在 $b'$ 下是 $S$。令最外圈的缓冲壳位于半径 $aR/10$ 内，取允许的最大 $n$，令 $F_i=\prod_{d=1}^n F_{i,r_d}$，此处 $i$ 为 $S$ 或 $T$。对加入共同记录的表，用 $F_S F_T\ge1$ 和 Cauchy 得
$$
 w(\{b,b'\}\subset V)^2
                 \le \left(\int F_T\,dw_b\right)
                        \left(\int F_S\,dw_{b'}\right).             \tag{5}
$$
每个因子都是[同表 (3)](dual.md)右侧的实际两层自旋多项式，故各自在自由耗尽中收敛。只在此后使用 (3)。这里的附加记录与两种第一位可行性无关，故 (5) 不需要先选一条见证路径。

按 $Z_{00},Z_{10}$ 展开每一外腿为两份副本相应 $H_S,H_T$ 的平均。对 $j$ 用 (3)，每个其它近腿在各自不交半径 $c_a R$ 小盒用单圈稿 (1)，得到近端乘积的一次范数上盖
$$
                        C_{a,A,m}\vartheta^n g_R^m R^{-p},
$$
$p$ 为近腿中的镜奇数。替身均只读各自壳，总体支在 $C_A R$ 盒内。投远腿到半径 $c l$ 小壳，取其所在副本的近标总奇部，另一份平均。若远腿为 $S$，普通远近传递再乘 $C(g_l/g_R)g_l$。若为 $T$，用镜奇传递再乘 $C(R/l)(g_l/g_R)g_l/l$。镜奇偶性不符的项为零，同一投影也允许先取镜奇部。每个因子由此上盖为 $C_{a,A,m}\vartheta^n\mathcal B$ 乘第一行的 $R^{-2}$ 或第二行的 $l^{-2}$。因 $\vartheta^n\le C_a R^{-\zeta}$，代回 (5) 得 (1)。

若 $V$ 里有两枚不相交的对，其和也可行。直接把四腿都置为 $T$，最后一段不用筛选，得 $C_{a,A,m}\mathcal B R^{-4}$，或当一枚含远站时得 $C_{a,A,m}\mathcal B l^{-2}R^{-2}$。更一般任一给定偶数支撑的码字可如此上盖，单独那四枚标签不必组成两个可行对。

## 边界

(1) 是分离标签的上盖。若近标距离随格距缩小，必须保留近对或距离权，不可忽略接触。尤其在没有距离平方权时，两个相邻近标在同类的贡献可能比相隔固定物理距离时大。这里尚无对[两种距离计数](../../20261211-ising-c4-09/bias/class.md#两个稀有量)首项的比较。
