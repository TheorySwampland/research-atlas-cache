# 比二点倒数更密的随机符号实源

ising-04，Lacia。用[一枚实窗](molecule.md)的体窗、[稀疏黏合 (3)–(5)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md)、[有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[环带偶融合](../../20261211-tangent-uniqueness/fk/fusion.md)、滑动幂 $1/2<a\le b<3/4$ 及[有号次高斯 (1)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)。均保留同题候选前提。这里的指数倾斜是同一三维精确临界、零场、无限体积自由态上的读数。所有随机符号仅为独立辅助变量，无数值抽样。

## 两个不同的单位

固定实际体切线 $Z$ 与光滑紧支实窗 $g$，**只要求**
$$
                  L_Z(g)=0.
$$
沿用[实窗稿](molecule.md)的远磁荷记号。写
$$
  M_g=E e^{Z(g)},\qquad m(v)=D\log M(g)[v],\quad
  \Sigma(v,w)=D^2\log M(g)[v,w],\quad \ell(v)=DL_Z(g)[v].
$$
给 $0<h\ll1$ 取实际体切线 $X=X^{[h]}$，使 $X(h\,\cdot)/a_h$ 与 $Z$ 同律。若 $Z$ 由固定高斯探针方差一的列实现，将该列的空间分母乘 $1/h$ 再归一即可。$K_X$ 为真实二点，$A_r=\sqrt{K_X(r)}$，故 $a_h=A_h/\sqrt{K_Z(1)}\asymp A_h$。

令 $B=(0,1)^3$，取固定充分小的 $\epsilon>0$，
$$
       n=\big\lfloor(a_h^2 h^{-\epsilon})^{1/3}\big\rfloor,\qquad
       N=n^3,\qquad t_h=a_h/N,\qquad s_h=N^{-1/2}.
$$
令 $p_i$ 为 $B$ 中的 $n^3$ 个等分立方中心，$\xi_i$ 是彼此独立且独立于 $X$ 的公平正负号。对任意实窗 $v$ 写
$$
         X_i(v)=X\big(a_h^{-1}h^{-3}v((\cdot-p_i)/h)\big).
$$
每个 $X_i$ 都有 $Z$ 的律，各处依然相关。$N/a_h^2\asymp h^{-\epsilon}\to\infty$，同时 $nh\to0$。取两个有限维实窗空间中的光滑有界系数族 $x\mapsto v_x,w_x$，$x$ 在 $\overline B$ 的邻域，要求
$$
                     \ell(w_x)=0\quad(x\in B).
$$
用 $v_i,w_i$ 表相应的中心值。定义
$$
 \begin{aligned}
   R_\xi&=M_g^{-N}\exp\left(\sum_i \xi_i X_i(g)\right),\\
   Y_h(v)&=t_h\sum_i (X_i(v_i)-\xi_i m(v_i)),\\
   W_h(w)&=s_h\sum_i (X_i(w_i)-\xi_i m(w_i)),\\
   f_v(x)&=\mathbf1_B(x)\ell(v_x),\qquad
   c_w=\int_B\Sigma(w_x,w_x)\,d^3 x .
 \end{aligned}
$$
$R_\xi$ 是各单窗归一后的乘积，其整组期望仍需计算。以下 $E_X$ 只对原场取平均。

## 结论

给定与 $\overline B$ 保持正距的外部实读数 $F$，允许依赖 $X$，要求 $E_X|F|^2$ 一致有界。可以取 $F=1$。则有某个 $\delta>0$，使
$$
  \boxed{\quad
   \left\|E_X[R_\xi F e^{Y_h(v)+W_h(w)}]
                -e^{c_w/2} E_X[F e^{X(f_v)}]\right\|_{L^2(\xi)}
                      \le C h^\delta .
  \quad}                                                            \tag{1}
$$
$X(f_v)$ 按方差范数理解。外部读数可先限为给定分离开集内的柱函数，再在这一局部信息中取二次逼近。常数对固定窗族及其系数的有界光滑集统一。只用到系数的一阶空间导数。各有限个实参数线性组合的情形也适用。

特别，$E_X R_\xi\to1$ 在符号的二次均方成立。除以这一随机分母，(1) 给任意固定的磁窗系数表在**典型固定符号**的实场倾斜下的矩母函数逼近，误差依符号概率趋零。在 $X$ 另取收敛子列时，$Y_h$ 读出该子列的真实磁化场，$W_h$ 读出与之独立的中心高斯量，后者协方差由 $\Sigma$ 作空间积分。可与分离的外部磁窗联合使用。矩收敛也依符号概率成立，因可在固定实参数小盒的有限个顶点及每个有理参数取 (1)，抽子列后几乎处处收敛，再用顶点指数界作一致可积。若 $X$ 未另取极限，也能逐项与当前 $X$ 的相应矩比较，由切线紧性或有限差分得到。

## 一处读数的两份副本

先处理 $r=1,2$ 份独立同律的 $X$，用同一组 $\xi$。小窗 $z_{i,\xi}=\xi g+t_h v_i+s_h w_i$，以下先只比较各处归一乘子
$$
       D_i=E_{\xi_i}\prod_{j=1}^r
              \frac{\exp X_i^{(j)}(z_{i,\xi_i})}{M(z_{i,\xi_i})}.
$$
选一枚非负光滑紧支体概率窗 $\varphi$，作为参照取
$$
       D'_i=\prod_{j=1}^r
            \frac{\exp X_i^{(j)}(t_h \ell(v_i)\varphi)}
                         {M(t_h \ell(v_i)\varphi)} .
$$
二者的单处总期望均为一。对 $Z$ 单位的第 $j$ 份远磁泛函，其余份取期望，系数分别是
$$
    E_{\xi_i} L_Z(z_{i,\xi_i})
        =t_h\ell(v_i)+O(s_h^2),\qquad
    L_Z(t_h\ell(v_i)\varphi)
        =t_h\ell(v_i)+O(t_h^2) .                                   \tag{2}
$$
因为 $L_Z$ 奇，故它在 $\pm g$ 的导数相同。令全部副本同时翻号。$D_i$ 的奇部一次范数是 $O(s_h)$，因零扰动时符号平均给偶函数。还有，$D_i$ 的各单份远磁系数乘积的平均为 $O(t_h^2)$，即
$$
           \left|E_{\xi_i} L_Z(z_{i,\xi_i})^2\right|
                                      \le C(t_h+s_h^2)^2\le C t_h^2 .
$$
这里用到每一个符号上 $L_Z(\xi g)=0$。$D'_i$ 同样满足这些界。以上常数来自固定紧支窗的实指数矩及远磁泛函的局部连续性。

给第 $i$ 个中心选缓冲半径 $\rho$ 的固定小倍数，$1/n\le\rho\le1$，条件于各层缓冲外部。记
$$
         D_\rho^* = A_\rho/a_h,\qquad \tau=h/\rho.
$$
按[单处奇偶分解 (3)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md)，每层的条件密度除以边际后，减一的奇部为单磁首项加 $O(\tau^\eta D_\rho^*)$，偶部为 $O(\tau^\eta (D_\rho^*)^2)$，其中 $\eta>0$ 统一。对本页的 $D_i$ 或 $D'_i$，单层首项的条件系数至多 $C D_\rho^*$ 乘以 (2) 的 $Z$ 单位磁荷。将两层条件密度相乘，再对相应局部读数积分。只有一层奇部时，余项用同时翻号奇部的 $O(s_h)$。两层奇部相乘时，同取首项用上面的 $O(t_h^2)$，其余均多付 $\tau^\eta$。至少一层出现偶余项时也有同一增益。故
$$
 \begin{aligned}
  |E[D_i-D'_i\mid\text{外部}]|
    &\le C\big[(s_h^2+s_h\tau^\eta)D_\rho^*
                    +(t_h^2+\tau^\eta)(D_\rho^*)^2\big],\\
  |E[D_i-1\mid\text{外部}]|+
  |E[D'_i-1\mid\text{外部}]|
    &\le C t_h D_\rho^*
       +C\big[(s_h^2+s_h\tau^\eta)D_\rho^*
                    +(t_h^2+\tau^\eta)(D_\rho^*)^2\big] .
 \end{aligned}                                                      \tag{3}
$$
可始终先在给定 $h,n,\rho$ 的实现格列上作这些条件估计。单处真实格磁荷随网格传到 (2)，取格限时才使用零磁荷和误差式，未断言在每张近似格上精确相消。全部条件余项是逐图样密度界，符号窗和实指数只花相应的一次范数。下文始终按这种先格后尺度的顺序。

## 为什么允许 $N/a_h^2$ 按幂增长

取 $\epsilon$ 足够小使
$$
       \epsilon<1,\qquad 2b+\epsilon<3,\qquad
         \epsilon<\eta\big(1-(2b+\epsilon)/3\big).
$$
则 $\tau\le nh\lesssim h^{1-(2b+\epsilon)/3}$，$A_\rho\lesssim\rho^{-b}$。由
$$
 \begin{aligned}
     N t_h/a_h&=1, & N s_h^2/a_h&=1/a_h,\\
     N s_h/a_h&\asymp h^{-\epsilon/2},&
     N/a_h^2&\asymp h^{-\epsilon},&
     N t_h^2/a_h^2&=1/N ,
 \end{aligned}
$$
(3) 第一行至多 $C h^\delta N^{-1}\rho^{-2b}$，第二行至多 $C N^{-1}\rho^{-2b}$。这里 $1/a_h\lesssim h^a$，$\delta>0$ 可缩小。若只用二点尺度的偶投影，第一行最后的 $\tau^\eta$ 就会丢失，不能这样选 $N$。

照[稀疏黏合 (4)–(5)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md)展开两乘积。每个非空子集 $I$ 在其中出现时，取
$$
        \rho_i=\min\big(\{1\}\cup\{|p_i-p_j|_\infty :
                                     j\in I,\ j\ne i\}\big).
$$
各自用足够小的同一比例取缓冲，使彼此及外部读数分离。给定外部后不同缓冲的内部条件独立。故 $r$ 份外部读数的乘积 $\mathscr F$ 满足
$$
 \begin{aligned}
 \left|E\!\left[\mathscr F\!
       \left(\prod_i D_i-\prod_iD'_i\right)\right]\right|
   &\le E|\mathscr F|\, h^\delta
      \sum_{k\ge1}\frac{k C^k}{(k!)^{1-2b/3}}
     \le C' h^\delta E|\mathscr F| .                                \tag{4}
 \end{aligned}
$$
每个子集的乘积差只让一处付带 $h^\delta$ 的界。最近距离乘积求和使用 $4b<3$。若先作格估计，$\mathscr F$ 可先取固定光滑窗的有界连续柱读数，(4) 传到切线后由局部可测逼近推广。带外部未知量的二次比较取 $\mathscr F=F(X^{(1)})F(X^{(2)})$。

## 参照乘积及归一常数

在一层上，参照乘积的分母对数为 $O(N t_h^2)=O(h^\epsilon)$。指数的窗是
$$
       f_h(x)=N^{-1}\sum_i\ell(v_i)h^{-3}\varphi((x-p_i)/h).
$$
有 $\|X(f_h-f_v)\|_2=O(h^{\delta'})$。核对时先把 $f_v$ 在每个格胞内换为中心值，代价 $O(1/n)$。小窗对自身及有界多个近格的二次配对总量至多 $C A_h^2/N$，格胞平均的同样量至多 $C A_{1/n}^2/N$，混合项由 Cauchy 也可。远格以中心间距 $d$ 作两次差分，用[二点导数](../../20261211-conformal-locality/local/point.md)及滑动幂，误差至多 $C n^{-2}d^{-2-2b}$ 乘每对的 $N^{-2}$ 权重。按档求和至多 $C n^{2b-3}$，因 $2+2b>3$。诸项均为正幂小量。由有号次高斯或先用绝对窗的 Wick 与二点行和，指数也可在任一固定有限次均方范数换成 $e^{X(f_v)}$，仍有正幂。故 (4) 的参照期望为
$$
              \big(E_X[F e^{X(f_v)}]\big)^r+O(h^{\delta'}).
$$
对 $r=1,2$ 分别使用 (4)，在 $\xi$ 的二次范数内得到
$$
 \left\|E_X\!\left[
 F\prod_i\frac{e^{X_i(z_{i,\xi_i})}}{M(z_{i,\xi_i})}\right]
                         - E_X[F e^{X(f_v)}]\right\|_2=O(h^{\delta''}).
$$

最后算每一处被除掉的数。由 $\log M$ 在 $\pm g$ 上的一阶项互为相反数、二阶项相同，
$$
 \begin{aligned}
  &\sum_i\big(\log M(z_{i,\xi_i})-\log M_g
                         -\xi_i(t_h m(v_i)+s_h m(w_i))\big)\\
  &\hspace{20mm}=\tfrac12 N^{-1}\sum_i\Sigma(w_i,w_i)
                      +O(Ns_h^3+N t_h s_h+N t_h^2)
                 =c_w/2+O(h^{\delta'''}) .
 \end{aligned}
$$
误差对符号表一致。代回即得 (1)。

## 实参数的形状微调

在没有 $w$ 时，允许改成每处确定实窗
$$
                    z_{i,\xi}=\xi g+t_h v_i+O(t_h^2)
$$
且余项在固定紧支光滑窗的有界集内一致。此时 $M(z_{i,\xi})$ 的一次项仍为 $\xi t_h m(v_i)$，累计二次误差 $O(Nt_h^2)$。上述比较全不变。特别允许
$$
              z_{i,\xi}=\xi e^{\alpha\xi t_h}(g)_{\beta\xi t_h},
               \qquad v_i=\alpha g+\beta Vg ,                      \tag{5}
$$
即按符号作相反微小振幅和伸缩。若不减去符号相关的确定一次项，整张表多出的乘数依符号概率趋一，因 $t_h\sqrt N\to0$。这里不需在复参数上估计大配分的倒数。
