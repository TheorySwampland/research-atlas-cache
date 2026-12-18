# 变源下逐壳扣去磁接触

使用[每一步的速度 (4)](speed.md)、[磁压截距 (2)–(3)](intercept.md)、[空间矩 (1)](weighted.md)、[实际外壳 (1)–(3)][shell]、[一侧预测 (4)][slope]、[接触修正 (1)–(3)][contact]、[条件实源 (1)–(4)][source]以及相应上游前件。在 $t=\log R$ 取
$$
    \lambda(t)=-\partial_t\log g(e^t),\quad
           b_t=3-\lambda(t),\quad H(t)=e^{-3t}/g(e^t),\quad
           w(t)=t^{-1-\kappa}.
$$
在快支，以下每处 $w(t)$ 可换为任意预置的 $t^{-N}$。在慢支，$w$ 与[横面和 (2)](layer.md)读出的分块速度同阶。记 $T=R^3g_R$，$R$ 可先取整数。以下用 $\Theta^\circ$ 表校准的原格迹。分离迹在固定端为零，$\Theta^\circ$ 在场中仍有接触。

## 局部陈述

在原格锚点零的半宽 $2R$ 开盒内加实源 $h_x=f(x/R)/T$。$f$ 有固定的有界及 Lipschitz 上盖，盒外可固定任意图样 $\eta$。则有
$$
  \boxed{\displaystyle
         R^3 E^\eta_h[\Theta^\circ(0)+\lambda(t) h_0\sigma_0]
                                           =O(w(t)).}              \tag{1}
$$
可对任意固定个有同样上盖的源方向求混合导数，包括对 $h_0$ 明写的那一项求导。更精确地，令 $Y=\sum_{\rm in} f(x/R)\sigma_x/T$，$f$ 可有界复值且在零点满足同样的 Lipschitz 条件。则有未除分母的式子
$$
           R^3 E^\eta_0[(\Theta^\circ(0)+\lambda(t) h_0\sigma_0)e^Y]
                                              =O(w(t)).              \tag{2}
$$
这份控制关于外面全部固定值一致，未要求外界是临界态的典型图样。

## 每个外壳都带小系数

沿[外壳稿 (1)][shell]，写 $D_j=2^j,\ a_j=Q_{D_j}A_{D_j}$，$Q_r$ 是给定开盒外的条件期望，
$$
       k_j=\Pi(a_j-Q_{2D_j}a_j),\quad
       S=\sum_{j\ge j_0} k_j,\qquad
       S^{[m]}=\sum_{j_0\le j<m} k_j+\Pi a_m.
$$
这里 $j$ 是二幂壳号。$\Theta^\circ=S-d_* V$，其中 $V$ 是[接触稿][contact]的单站修正。按[一侧预测 (4)][slope]及[速度 (4)](speed.md)，
$$
                r^3\|Q_r S\|_\infty\le C w(\log r).
$$
这是指数权几何和作用在 $(\log r)^{-1-\kappa}$，取 $r^{1/2}$ 以下的档用几何尾即可。又[外壳 (3)][shell]在 $r=D_j$ 给 $Q_r S-a_j=O(r^{-3-\tau})$ 于上确界。两次条件期望均为上确界收缩。因此令 $w_j=(1+j)^{-1-\kappa}$，有
$$
           D_j^3\big(\|a_j\|_\infty+\|k_j\|_\infty\big)\le C w_j ,
                 \qquad |c(k_j)|\le C w_j .                         \tag{3}
$$
末式用[接触稿 (3)][contact]，每枚 $k_j$ 都在本档的外盒预测为零。取 $D_m\asymp R/400$。对每档用[条件实源 (3)][source]，其误差对插入的上盖一次齐次。于是
$$
 R^3 E^\eta_0[(\Theta^\circ(0)-d_m h_0\sigma_0)e^Y]
      =O\!\left((R^{-\tau}+R^{-\zeta})+w_m+
                \sum_{j_0\le j<m}w_j(D_j/R)^\zeta\right)=O(w(t)),
 \qquad d_m=\sum_{j_0\le j<m}c(k_j)-d_* .                             \tag{4}
$$
这里 $\zeta>0$ 是局部接触误差的幂，$V$ 的接触为一。末壳用 (3) 直接支付，$S-S^{[m]}$ 用外壳稿的上确界余量。**若只在末壳才使用小系数，就得不到 (4) 的量级。**

在均匀 $h=1/T$ 下，除以实分母再平均外表。由[实源压强式 (2)][ward]，
$$
        d_m=\frac{3\mathfrak p(h)}{h m(h)}-3+O(w(t))
                         =-\lambda(t)+O(w(t)).
$$
这里 $m(h)$ 是磁化，$R^3 h m(h)$ 有正下界。末步用[截距稿 (2)–(3)](intercept.md)；该步若只有指数的定性极限，则误差不足。用局部复磁上盖 $|E^\eta_0 \sigma_0 e^Y|\le Cg_R$ 代回 (4) 即为 (2)。实分母有正下盖，复分子在小参数盘有上述上盖，给 (1) 及其导数。可由一开始就使用 $\Theta^{[m]}=S^{[m]}-d_*V$，各式一样。

## 距离多项式和真正的正场微分

下面给出一项把 (1) 用于全格的方法。以 $s/T$ 为均匀源，$s$ 在正紧段。记
$$
             L_R=R^3(\Theta^{[m]}+\lambda(t) h_0\sigma_0).
$$
在源上沿任意固定有限张窗 $p_i(x/R)/T$ 求混合导数，$p_i$ 为固定次数的多项式，允许常数。对增长的窗，导数的意思是先截断这几份变动，求导后去截断。则有
$$
        \boxed{\displaystyle
               \partial_1\cdots\partial_k E_h L_R=O(w(t)).}          \tag{5}
$$
式中 $h_0$ 随变动一起改变，$\lambda(t)$ 保持固定。只对截断到邻近壳的局部 $L_R$ 使用这个带多项式的全格结论，以免把 $S$ 本身的多项式尾错当成指数尾。

证明时将变源拆成半宽 $2R$ 以内与以外。固定内区变化 $z$，在原均匀场给定外表后，定义
$$
    A(z)= E_h^\eta[L_R(z)e^{Y_{\rm in}(z)}],\qquad
    D(z)= E_h^\eta[e^{Y_{\rm in}(z)}].
$$
此处 $Y_{\rm in}(z)$ 只计新增源。两者只读邻接面，$D(0)=1$，各固定项系数分别为 $O(w(t))$ 和 $O(1)$，用 (2) 与实分母即可。外区变化记为 $Y_{\rm out}$。要展开的是
$$
        \frac{E_h[A(z)e^{Y_{\rm out}}]}
             {E_h[D(z)e^{Y_{\rm out}}]}
       =\left.\partial_u\log E_h
         \exp\!\left(Y_{\rm out}+\log D(z)+u A(z)/D(z)\right)
                                                   \right|_{u=0}.
$$
等式只需在形式级数内。右边的每项是一个联合累积量，恰有一个系数带 $w(t)$，其余内项一致有界。外区切成 $R$ 胞，直径超过固定常数时按[空间矩稿](weighted.md)选择一条空的正场环带，得 $C w(t)$ 乘胞直径多项式及指数尾。由此求和，得到 (5)。用同样证明对紧支于本胞的 $R^3 B$ 作表内微分，可把右侧换成 $O(1)$，由[条件实源稿][source]的无迹分量。对 $R^3 h_0\sigma_0$ 亦然。

(1) 用实际零场二点的局部斜率。若换为最终维数 $\Delta$，差中正好留下一份 $\lambda(t)-\Delta$，其积分收敛就是要证的结论。

[shell]: ../../20261212-ising-trace-ward/shell.md
[slope]: ../../20261212-ising-trace-ward/slope.md
[contact]: ../../20261212-ising-trace-ward/coefficient.md
[source]: ../../20261212-ising-trace-ward/source.md
[ward]: ../../20261212-ising-trace-ward/background.md
