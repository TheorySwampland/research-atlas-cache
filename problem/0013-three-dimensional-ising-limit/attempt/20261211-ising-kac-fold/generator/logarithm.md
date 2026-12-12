# 短长度权重的对数增长

Lacia，固定题定模型。采用[短长度与质心窗](central.md)的记号及全部候选输入。只需该稿 (A) 和 $d>1$ 版的 (B)。另用 t16w [质心窄窗 (1)][narrow] 和 [对称剪切 (2)–(4)][shear]。这些输入都允许逐枚归一磁切线使用共同上盖。本页在固定切线上加强 $p=0$ 的[短长度下界 (2)](central.md)，并给在质量上带的后果。

## 结论

令 $d_0=\delta_->0$ 为共同滑动下幂扣去 $1/2$ 后的值。固定 $Y\in K$，$W$ 满足 $\|(1+M)^sW\|\le C$、$|\langle W,\Phi\rangle|\ge c>0$，其中 $s>\delta_+$。写 $p$ 表内部位置概率，真长度为 $\Lambda=(\int x^2\,dp)^{1/2}$。考虑
$$
  F=\iint |x-z|\,dp(x)dp(z),\quad
  H_L(r)=n_Y(1/r)\|\mathbf1_{\{L\le r\}}W\|^2,\quad L=\Lambda,F,
                       \qquad N=\log(1/r).
$$
置
$$
            \gamma_\Lambda=\frac{d_0}{10+9d_0},\qquad
            \gamma_F=\frac{d_0}{2+d_0}.
$$
则对 $L=\Lambda,F$ 各有一个固定 $b_L>0$，使任意 $\gamma<\gamma_L$ 都有
$$
  \boxed{\quad
       N^{-\gamma}\max\{H_L(r), H_L(r N^{-b_L})\}
                              \longrightarrow+\infty .
  \quad}                                                            \tag{1}
$$
极限对上述 $Y,W$ 一致。特别地单个 $Y$、单个 $W$ 也有
$\limsup_{r\downarrow0}(\log(1/r))^{-\gamma}H_L(r)=\infty$。
对 $F$ 的部分不需要对称剪切。没有把两处的最大值换成任一指定尺度的下界。若 (A) 不成立，则这些结论不在本页的断言范围内。

取 $W=V=J[(1+m^2)^{-1}]$。对 $F$ 另用 02 [完整无原子][atom] 的[全扇区约定][scope]、06 [乘法与闭性][mass]以及 02 [磁源消去 (2)][source]。则 $L V\in\operatorname{Dom}M$，并有
$$
  \boxed{\quad
   \limsup_{\substack{q\to\infty\\q=2^j}}
   \frac{q^2 n_Y(q)}{(\log q)^\gamma}
     \|\mathbf1_{q\le M<2q} L V\|^2=\infty
                     \qquad (\gamma<\gamma_L).
  \quad}                                                            \tag{2}
$$
因此即使只能证明某一枚实际切线上的上带有界，若该切线在本页的 $K$ 内，已足以检出 $K$ 内某枚切线的某个 $c_j\ne1$。还未得到这种上盖。

## 用标准预解波代替 Fejér 核

取 $Q=1/4$。照[质心窗 (4)](central.md)，在 $q\in[Q,2Q]$ 上，$A_q$ 乘 $y^j=(1+m^2)^{-j}$ 的低质量首项均为一，余项常数为 $C C_0^j$。在 $X=Y^{[1/t]}$ 的单位中令
$$
           n=\lfloor c_1 N\rfloor,\qquad
           \rho=C_1\log N/n,\qquad
           v_\rho(m)=\frac{\rho^2}{\rho^2+m^2},\qquad
                    z=\frac{1-\rho}{1+\rho}.
$$
$c_1$ 小，$C_1$ 大，$N$ 充分大后 $0<\rho<1$。第一类 Chebyshev 多项式满足
$$
 v_\rho(m)=\rho y
         \left(1+2\sum_{j\ge1}z^j T_j(2y-1)\right).
$$
确实右边由圆盘 Poisson 核求和即为 $\rho^2y/(1-(1-\rho^2)y)$。截至 $j\le n$ 后除以在 $y=1$ 处的值，得 $g_n(m)$，使
$$
 \begin{aligned}
       &g_n(0)=1,\qquad
          |g_n(m)-v_\rho(m)|\le C e^{-2n\rho}y,\\
       &g_n(m)=\sum_{j=1}^{n+1}a_j y^j,\qquad
                          \sum_j |a_j|\le C_2^{n+1}.
 \end{aligned}                                                      \tag{3}
$$
首式用 $z\le e^{-2\rho}$ 且 $\rho/(1-z)\le1$。递推 $T_{j+1}=2xT_j-T_{j-1}$ 给第二式，共同底数 $C_2$ 可在 $c_1,C_1$ 前选。

令 $R=C_3N,\ t=r/R$，回到 $Y$ 定义 $Z=J_Y[g_n(tm)]$ 和
$$
        \ell=t/\rho\asymp r/\log N,\qquad
        Z_0=J_Y[(1+\ell^2 m^2)^{-1}] .
$$
取 $c_1$ 充分小、$C_3$ 充分大。[质心窗 (5)–(7)](central.md) 用到的只有系数和的指数上盖、$g_n(0)=1$、磁波及长尾上盖。由 (3) 得 $\|J_X g_n\|\le C h_X(\rho)$ 及相同的指数长尾。故
$$
 \begin{aligned}
    &\|(1+M)^{-s}(A_{q/t}Z-\Phi)\|\le C r^{c'},\\
    &\|(1-\mathbf1_{\Lambda\le r})Z\|\le C r^2,\qquad
       \|Z-Z_0\|\le C N^{-10} h_Y(1/\ell),
                           \qquad q\in[Q,2Q].
 \end{aligned}                                                      \tag{4}
$$
这里 $c'>0$，$C_1$ 只须使 $e^{-2n\rho}\le N^{-12}$，因 $h_X(\rho)\gtrsim\rho^{\delta_+}$。大能量余项可用 $t^s h_Y(1/\ell)\le C t^{s-\delta_+}$。最后一项只有相对精度，不能在第一式中直接换回 $Z_0$。

## 转动上盖与远位置尾

以 $[Q,2Q]$ 上固定光滑紧支概率密度 $\chi(q)$ 平均，令
$$
           G=\mu(\widehat\chi_c(x/t)),\qquad
             \widehat\chi_c(v)=\int\cos(qv)\chi(q)dq,\qquad
           B=\mu(\min(1,x^2/\ell^2)).
$$
换至 $Y^{[1/\ell]}$，$Z_0/h_Y(1/\ell)$ 就是标准 $V$，$G$ 的频率尺度是 $\ell/t=1/\rho$。故由 t16w [窄窗 (1)、(8)][narrow]，对任意固定 $\epsilon>0$ 有
$$
              \|BG Z_0\|^2
                      \le C_\epsilon N^{-1+\epsilon}n_Y(1/r).
                                                                    \tag{5}
$$
这里可在该稿中对 $1$ 取充分接近的严格下幂。$\rho=O((\log N)/N)$ 且 $n_Y(1/\ell)/n_Y(1/r)\le C(\log N)^{2\delta_+}$，对数均已吸收。式 (5) 经 (4) 也适用于 $Z$。

由 t16w [对称剪切 (2)、(4)][shear] 在标准预解波上有
$$
       \langle Z_0,\mu(\mathbf1_{|x|>u})Z_0\rangle
                 \le C n_Y(1/\ell)(\ell/u)^{5/2}
                                    \qquad(u\ge\ell).
$$
确实分段积分 $e^{-(u/\ell)M}$，低剪切质量的全变差为 $O(D^{5/2})$，高端有多项式界。对尾概率作分部或二幂求和遂得
$$
       \langle Z_0,\mu(x^2\mathbf1_{|x|>u}) Z_0\rangle
                 \le C n_Y(1/\ell)\ell^2(\ell/u)^{1/2}.
                                                                    \tag{6}
$$
以下只在谱事件的范数中用 (4) 换回 $Z$，不会对 $Z-Z_0$ 直接乘这个无界乘子。

## 两个尺度

由 (4)、$|\langle W,\Phi\rangle|\ge c$，大 $N$ 时
$$
          c/2\le|\langle W,\mathbf1_{\Lambda\le r}GZ\rangle| .       \tag{7}
$$
固定 $0<a<1/2$，按 $B\ge N^{-a}$ 与其余分开。第一部分由 (5) 给
$C_\epsilon N^{(-1+2a+\epsilon)/2}\sqrt{H_\Lambda(r)}$ 的上盖。

先处理真长度。另取 $0<b<a/2$。在 $B<N^{-a}$ 而 $\Lambda>rN^{-b}$ 的事件上，令 $u=rN^{a/2-b}/2$。有
$$
   \mu(x^2\mathbf1_{|x|\le u})\le u^2 B,\qquad
   \mu(x^2\mathbf1_{|x|> u})\ge (3/4) r^2 N^{-2b},
$$
因为 $u\ge\ell$。按 (6) 在 $Z_0$ 上对该事件取范数平方，再用 (4) 代回 $Z$，至多
$C_\epsilon N^{5b/2-a/4+\epsilon} n_Y(1/r)$。
剩余 $\Lambda\le rN^{-b}$ 的部分只须 $\|Z\|\le C h_Y(1/\ell)$。用 $n_Y(1/r)/n_Y(N^b/r)\le C N^{-2d_0 b}$，(7) 给
$$
   1\le C_\epsilon\left(
     (N^{-1+2a+\epsilon}+N^{5b/2-a/4+\epsilon})H_\Lambda(r)
            + N^{-2d_0 b+\epsilon} H_\Lambda(r N^{-b})\right).
                                                                    \tag{8}
$$
选 $1-2a=a/4-5b/2=2d_0 b$，共同值正是 $\gamma_\Lambda$，取 $b_\Lambda=b$ 即得 (1) 的真长度部分。

对 $F$ 只用 (5)。因 $\mu(x)=0$，
$$
             \mu(|x|)\le F\le 2\mu(|x|)
                      \le 2(\ell+\Lambda)\sqrt B .
$$
最后一项在 $|x|\le\ell$ 及外侧分别用 Cauchy。于是 $\Lambda\le r,\ B<N^{-a}$ 时 $F\le 4 rN^{-a/2}$，第一部分 $F\le2r$。将 (7) 从一开始用 $r/4$ 代替 $r$，$N$ 只改一个有界量，结果为
$$
    1\le C_\epsilon\left(
          N^{-1+2a+\epsilon} H_F(r)
                     +N^{-d_0 a+\epsilon} H_F(r N^{-a/2})\right).
                                                                    \tag{9}
$$
选 $1-2a=d_0 a$，得共同值 $\gamma_F$，$b_F=a/2$。以上证明了 (1)。

## 质量带

取 $W=V$，$L=\Lambda$ 或 $F$。参见本端[调和迹的平均距离 (2)–(4)](../path/distance.md)。这里没有角窗，也不截掉原点，故须保留 $V$ 的源项。质量平方 $H=M^2$ 的半个二重对易子为 $\Gamma$。对 $V$ 的谱测度，几乎处处有
$$
                 \Gamma(L,L)=c_L,\qquad
                 c_\Lambda=1,\qquad c_F=4/3 .
$$
$\Lambda$ 用 $\Gamma(\Lambda^2,\Lambda^2)=4\Lambda^2$，先取 $\sqrt{\Lambda^2+\epsilon}-\sqrt\epsilon$，再用无零长度。$F$ 的位置导数在抽样点 $x$ 为
$$
      2\int\operatorname{sgn}(x-z)\,dp(z)=4p((-\infty,x))-2.
$$
由完整无原子，分布函数作用于按 $p$ 所抽的点给均匀分布，方差为 $4/3$。这里需要几乎每一份 $p$ 无原子。

具体地对上述两个乘子和在其上作的 Lipschitz 截断，用
$$
 \Re\langle (H+1)^{1/2}g(L)V,(H+1)^{1/2}h(L)V\rangle
   = c_L \langle V,g'(L)h'(L)V\rangle
                            +g(0)h(0)\langle\Phi,V\rangle .          \tag{10}
$$
先取有界光滑实函数和有界柱乘子，用 $(H+1)V=\Phi$、[磁源消去 (2)][source] 与半个双对易子展开。紧剖面在零点的一阶导数可先扣线性项再缓截，或直接用二阶 Taylor、$\mu(x)=0$ 及磁热波的二阶长度上盖得 $\mu(g)\Phi=g(0)\Phi$。光滑柱函数用多项式在读数盒到一阶的逼近。对 $\Lambda$ 可用 $\mu(x^2/(1+x^2/j^2))$ 代 $\Lambda^2$，先固定 $\epsilon$；因单位置导数的平方至多四倍该单位置函数，根号后 $\Gamma\le1$。对 $F$ 将距离先取 $\sqrt{(x-z)^2+\epsilon^2}-\epsilon$，再按全距离乘两端同一尺度的光滑位置窗，单位置导数一致有界，在紧盒以分离变量近似，用 [06 乘法与闭性][mass]。两种情形底空间都由 $1+2\Lambda$ 控制，导数由所给上盖收敛于联合谱与位置取样的二次范数。(10) 在逼近差上给出图收敛，也适用于恒等函数和正部截断，折点先避开 $V$ 谱的可数原子。这样还证明了 $L V\in\operatorname{Dom} M$。

记 $v=LV,\ w_h=(h-L)_+ V,\ P=\|\mathbf1_{L<h}V\|^2$。由 (10) 和 $L(h-L)_+\ge0$，
$$
   c_L P\le|\langle Mv,M w_h\rangle|,\qquad
       \|w_h\|\le h\sqrt P,\qquad
       \|M w_h\|^2\le c_L P+h^2\langle\Phi,V\rangle .
$$
把配对在 $q\asymp 1/h$ 处分开，低段的两份质量均移到第一槽，高段各留一份，用 Young 即得
$$
  \|\mathbf1_{L\le h}V\|^2
    \le C\left(q^{-2}\|\mathbf1_{M\le q}M^2 v\|^2+
                 \|\mathbf1_{M>q}M v\|^2+h^2\right).               \tag{11}
$$
用折点 $h'>h$ 再单调取极限。若 (2) 左边有限，则各二幂带
$\|\mathbf1_{q\le M<2q}M v\|^2\lesssim(\log(2q))^\gamma/n_Y(q)$。
在 (11) 两端求和，低段 $1\le k\le q$ 另有 $(k/q)^{2-2\delta_+}$，高段 $k>q$ 有 $(q/k)^{2d_0}$，均能吸收对数的比。$M<1$ 用普通范数。于是 $H_L(h)\lesssim (\log(1/h))^\gamma$，与 (1) 矛盾。

## 在整个不变集上一致上盖时

若要找 $K$ 上某一处的非单位系数，可允许更大的统一对数损失。具体取 $W=V$，
$$
       \gamma'_\Lambda=\frac{d_0}{5+9d_0},\qquad
       \gamma'_F=\frac{d_0}{1+d_0}.
$$
对 $\gamma<\gamma'_L$，若 $H_L(r)=O(N^\gamma)$ 对 $Y\in K$ 一致，则不能有 (A)。同样可用 (2) 中相应各带的统一有界性作假设。

证明。只须考虑 $\gamma\ge0$。对 (8) 最后那一项，$Z_0/h_Y(1/\ell)$ 是换元后的标准预解波，故再按假定的统一上盖，在 $\Lambda\le rN^{-b}$ 事件上它的平方范数至多
$$
       C_\epsilon N^{-2d_0 b+\epsilon} .
$$
确实新阈值是 $rN^{-b}/\ell\asymp N^{-b}\log N$，新上盖的对数损失只按 $\log N$ 固定幂计，取足够小的 $\epsilon$ 即可吸收。用 (4) 代回 $Z$，(8) 的末项指数遂改为 $-4d_0 b+\epsilon$。选 $1-2a=a/4-5b/2=4d_0 b$，即得共同值 $\gamma'_\Lambda$。同理在 (9) 的第二项用 $F$ 小事件，指数可改为 $-2d_0 a+\epsilon$，取 $1-2a=2d_0 a$ 得 $\gamma'_F$。各自与假设的上盖矛盾。(11) 用的是共同常数，故谱带版也成立。

## 较强的远端输入

若另取 06 [远位置尾 (2)](../../20261211-c4-06-exterior-response/recovery/far.md)，可用其任一有效尾幂 $\tau\in(5/2,3)$ 代替 (6) 前的 $5/2$。(6) 最后一因子变为 $(\ell/u)^{\tau-2}$，(8) 中 $5b/2-a/4$ 改为 $\tau b-(\tau-2)a/2$。因此 $\gamma_\Lambda,\gamma'_\Lambda$ 分别可提高到
$$
 \frac{(\tau-2)d_0}{(\tau+2)d_0+2\tau},
     \qquad
 \frac{(\tau-2)d_0}{(\tau+2)d_0+\tau}.
$$
只在这一改进上用该稿。

[narrow]: ../../20261211-conformal-locality/marginal/central.md
[shear]: ../../20261211-conformal-locality/midpoint/symmetric.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/exclude.md
[scope]: ../../20261211-ising-c4-02-entropy/infinite/scope.md
[mass]: ../../20261211-c4-06-exterior-response/scalar/mass.md
[source]: ../../20261211-ising-c4-02-entropy/front/variance.md
