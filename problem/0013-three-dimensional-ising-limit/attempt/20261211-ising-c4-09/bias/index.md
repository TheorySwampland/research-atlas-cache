# 小虚源上一个实核的负惯性指数

沿用[逐腿稿 (1)–(3)](mark.md)及 10 端[三个平均校准 (1)](../../20261211-ising-c4-10-replica-coupling/energy/balance.md)的候选前提。用 t13s [相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)的远平移推论。此处矩阵在**有限距离**上，不先取远端极限。真实模型尚缺负惯性指数有限的证明。

## 只从正锥取两两之差

固定光滑非负紧支面概率窗 $\rho$，记 $\rho_r(z)=r^{-2}\rho(z/r)$。固定一枚实际切线的面迹 $X$。给定 $r=2^{-j}$，$j\ge1$，以及正整数 $l$，置 $f=\rho_r,\ g=\tau_{l e_1}f$，$K(f,g)=E[X(f)X(g)]$。写
$$
 \begin{aligned}
  M(h)&=E\cos X(h),&
  v_f(h)&=E[V_X(f)\sin X(h)],\\
  T_f(h)&=v_f(h)-a\,D_f M(h),\\
  R_{f,g}^a(h)&=M(h)D_g T_f(h)-T_f(h)D_g M(h)
                             +a K(f,g) M(h)^2 .                   \tag{1}
 \end{aligned}
$$
这里 $a\ge0$，$D_f$ 指沿源方向的导数，$V$ 为 t13v [单槽伸缩修正 (1)](../../20261211-ising-kac-fold/generator/velocity.md)。其与普通磁指数的配对可用展开式算出，故 (1) 只涉及同一枚切线的有限窗和真面双法向导数。

对 $\epsilon>0$，允许任意有限张非负紧支光滑面窗 $h_i$，要求 $\int h_i<\epsilon$。记
$$
    n_-(f,g,a,\epsilon)
      =\sup_{\{h_i\}}\,\#\left\{\text{矩阵 }
             \big[R_{f,g}^a(h_i-h_k)\big]_{ik}
                       \text{ 的严格负特征值，计重数}\right\}.
$$
有以下判据。
$$
 \boxed{\quad
 \begin{gathered}
     \text{Comparator C}\\
     \Updownarrow\\
     \forall X\quad\exists a_X<\infty,\ a_X\ge0,\quad
     \forall j\ge1\quad\exists\text{ 任意大的 }l
        \quad\exists\epsilon>0,\quad n_-(f,g,a_X,\epsilon)<\infty .
 \end{gathered} \quad}                                              \tag{2}
$$
$\epsilon$ 可依赖 $X,j,l$。反向成立时，实际上可取 $a_X=0$、全部 $j,l,\epsilon$，且 $n_-=0$。若 C 失败，某条切线对每个 $a\ge0$ 都有一个 $j$，使**每个充分大的整数 $l$** 和**每个** $\epsilon>0$ 均有 $n_-=\infty$。窗的两两差允许带号，不能径直当作同号虚源。

## 有限距离的有号权

取独立同律 $Y$，$S=X+Y,\ D=X-Y$。写
$$
        Z_{f,g}^a=
            \tfrac12 S(g)\big[V_X(f)+V_Y(f)+a S(f)\big]+a K(f,g).
$$
$Z_{f,g}^a$ 在整面二副本上的一次范数有限。交换、同时翻号及独立性给
$$
        R_{f,g}^a(h)=E[Z_{f,g}^a e^{iD(h)}] .                       \tag{3}
$$
例如 $E[X(g)V_X(f)\cos X(h)]=D_g v_f(h)$，分居两层的两项各给 $-v_f(h)D_gM(h)$，再用前面的二分之一。若 C 成立，按上引逐腿稿 $V_X=\Delta X$，$\Delta>0$。给出差场后两枚和场的非负窗乘积有非负条件均值。故 (3) 是正测度的特征泛函，对每个 $a\ge0$ 均无负特征值。这里的条件均值只需对有界非负柱函数使用，可在格上先给出全图两层的逐站乘积，再对固定窗口取极限。

对任一固定 $f,g,a$，若有一个实柱多项式 $P$ 使
$$
                       E[Z_{f,g}^a P(D)^2]<0,                       \tag{4}
$$
则 $n_-(f,g,a,\epsilon)=\infty$ 对全部 $\epsilon>0$ 成立。

先把 $P$ 的窗拆成非负光滑窗的差，用 $(e^{i\delta D(h)}-1)/(i\delta)$ 代换每一枚非负窗读数，取 $\delta>0$ 充分小，得到有限个 $\int h_i<\epsilon/2$ 的指数之和 $F(D)$，使 $E[Z_{f,g}^a |F|^2]<0$。确实每个差商绝对值至多 $|D(h)|$，乘 $|Z_{f,g}^a|$ 后任意固定柱多项式仍可积，由 $V(f)$ 的二次上界与磁窗全部矩即得。

再取非负窗 $u$，$\int u<\epsilon/2$，使 $U=e^{iD(u)}-E e^{iD(u)}$ 的二阶矩 $E|U|^2>0$。可用有正方差的一枚窗取充分小的正倍数。对任意 $m\ge1$，以 $U_i$ 表平移至 $iLe_2$ 的同一读数，$1\le i\le m$。当 $L\to\infty$，
$$
 E[Z_{f,g}^a |F|^2 U_i\overline{U_k}]
       \longrightarrow
       {\bf1}_{i=k} E|U|^2 E[Z_{f,g}^a |F|^2] .                   \tag{5}
$$
先用有界局部柱函数在一次范数逼近 $Z_{f,g}^a |F|^2$。对这样的逼近由多片相对混合及两层独立即得 (5)。$U_i$ 一致有界，故可去掉逼近。特别**没有**要求 $V_X(f)$ 局部，也无需对 $l$ 一致的混合。固定 $m$，左侧在充分大 $L$ 时严格负定。将全部 $FU_i$ 展成指数，窗仍在规定的正锥小球中，(3) 给出原矩阵的 $m$ 维严格负子空间。$m$ 任意，证得断言。

## 从校准过的读数得到一个负方向

若 C 失败，按[校准判据 (1)](../../20261211-ising-c4-10-replica-coupling/energy/balance.md)有一枚 $X$，对每个 $a\ge0$ 可取 10 端递增奇柱多项式类中的 $G$，
$$
       p_X(G)=d_X(G)=u_X(G)=1,\qquad b_X(G)>\bar\alpha+2a,
       \qquad \bar\alpha=\limsup_{l\to\infty}\frac{-lK'(l)}{2K(l)} .
$$
沿用[逐腿稿](mark.md)的 $N,B^*$，以 $M_+$ 表该稿调用的 $\mathcal L_+[S(\cdot)H(D)]/2$ 这一正标记，$O(fH)=(\int f)E H(D)$。对精确梯度有
$$
    B^*(\nabla G)>\bar\alpha N(\nabla G)
                          +a M_+(\nabla G)+a O(\nabla G).
$$
将梯度拆成有限个非负窗乘实多项式平方之和，平方可取翻号偶部，则至少有一项 $qP^2$ 仍严格满足此式。借固定次数、固定支撑上四个泛函对位置权的一致范数连续性，可把 $q$ 换成某个 $\tau_y\rho_{2^{-j}}$。具体地先以 $q*\rho_{2^{-j}}$ 逼近 $q$，再在卷积正和中取一项。平移所有测试使 $y=0$，不改变四个泛函，因远端方向及有限平移不影响首项。若需核对 $B^*$ 的平移，直接在其删图定义中同时平移三枚点，再用远端首项即可。

对这一固定的 $f,P$，取远窗 $g=\tau_{le_1}f$，由[逐腿稿 (2)](mark.md)、远端首项和 $K(f,g)/K(l)\to1$，
$$
    \limsup_{l\to\infty}\frac{E[Z_{f,g}^a P(D)^2]}{K(l)}
         \le (\bar\alpha N-B^*+aM_++aO)(fP^2)<0 .
$$
遂有 (4) 对全部充分大的 $l$ 成立。代 (5) 即证 (2)。

此处只用到一阶可积有号权，各个 $l$ 下总变差有限并不能限制负惯性指数。要从 (2) 得到全律，还须从真实铁磁结构推出这些小虚源差表的下界。
