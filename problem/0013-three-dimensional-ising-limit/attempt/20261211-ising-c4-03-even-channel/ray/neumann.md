# 应力点源的余弦判据

ising-max-03，Lacia。题定临界自由态的每一条实际切线 $X$。采用本端[短长度 (2)](moment.md)、02 [应力方向 (1)][quotient]、[余弦支撑及两端尾][zero]、[内部型 (3)][internal]、[共同图稠密性 (1)][slope]、t16w [旋转保持支撑 (4)][direction]、06 [径向能量 (3)–(5)][energy]和[正弦判据][single]及各自候选上游。后六稿 Git blob 依次为 `404f95dcc420`、`117ab71c6d9a`、`67aabb3963d0`、`e27e43c81517`、`cc8c6d376383`、`0457b271ab85`。无需不变测度。

## 结论

写 $H=M^2,\ \mathcal V=\operatorname{Dom}M,\ L_r=\mathbf1_{\Lambda\le r}$。记
$$
 \begin{gathered}
     J_c=J_t+J_\ell/2,\qquad U=J_c1,\qquad d\rho_c=d\rho_2+d\rho_\ell/4,\\
     C_p=J_c\frac p{M^2+p^2},\qquad
     a_c(p)=\langle U,C_p\rangle=\int\frac p{u^2+p^2}\,d\rho_c(u)\asymp1 .
 \end{gathered}
$$
$U\in\mathcal V^*$，$C_p\in\mathcal V$，$p>0$。令 $\zeta$ 为全偶首项 $c_X$ 的局部 Riesz 代表，$c_X(w)=\langle\zeta,w\rangle$ 于任一真长度有界带。则
$$
 \boxed{\quad \Delta_X^+(p)=2p\|e^{-p\Lambda}\zeta\|^2-\frac1{a_c(p)}
     =\frac1p\left\|(H+p^2)^{1/2}
            \left(e^{-p\Lambda}\zeta-\frac{C_p}{a_c(p)}\right)\right\|^2
                  \ge0 .\quad}                                    \tag{1}
$$
若某枚 $p>0$ 取等，必有
$$
 \boxed{\begin{aligned}
   a_c(q)&=a_c(p)\quad(q>0),\qquad d\rho_c(u)=2a_c(p)\,du/\pi,\\
   a_c(p)L_r\zeta&=J_c\frac{\sin(rM)}M\qquad(r>0),\\
   Z_X&=0\qquad(\Lambda>0).
 \end{aligned}}                                                    \tag{2}
$$
特别地，该条件会推出[奇剪切单点判据 (2)](impedance.md)的全部等号。未从单条切线的 $Z_X=0$ 反推 $J_\ell$ 消失。

## 至长度零点的型

取实偶 Schwartz 窗 $\chi$，$\chi(0)=1$，Fourier 支在 $[-1,1]$。$U_\epsilon=J_c\chi(\epsilon M)$ 支在 $\Lambda\le\epsilon$，范数 $O(\epsilon^{-1/2})$，在 $\mathcal V^*$ 收敛到 $U$。特别对有界光滑且导数有界的长度窗 $f$，有 $f(\Lambda)U=f(0)U$，因为 $(f-f(0))U_\epsilon$ 普通范数趋零。双交换公式与局部化按 06 径向能量稿使用，在 $\mathcal V$ 与 $\mathcal V^*$ 上这些窗有界。$L_0\zeta=0$ 直接由 $\|L_l\zeta\|\lesssim\sqrt l$。

令 $z_b=C_b/a_c(b)$。在 $bl\le1$ 上有
$$
       \|L_l(z_b-\zeta)\|\le C\sqrt l(bl)^\eta,\qquad
       \|L_l z_b\|\le C\sqrt l\qquad(b,l>0).                         \tag{3}
$$
首式用 02 全偶首项取伴随后与[短长度 (2)](moment.md)同一二幂求和，$J_c$ 的低质量积分为 $a_c(b)$，$J_\ell$ 项按其自身的 $O(u)$ 质量上盖即可。$bl>1$ 用 $z_b$ 全范数。又
$$
     H z_b=\frac b{a_c(b)}U-b^2z_b,\qquad \|Mz_b\|\le C\sqrt b .
$$
对实的光滑紧支或指数衰减窗 $f$（导数也如此），$f z_b\to f\zeta$ 于 $\mathcal V$。事实上普通收敛由 (3)。对 $v=z_b-z_{b'}$，
$$
           \|M(fv)\|^2=\Re\langle f^2 v,Hv\rangle+\|f' v\|^2 .
$$
若保留零点谱则末项去掉零点，它对各 $z_b$ 均无贡献，由 (3) 令 $l\downarrow0$。第一项的 $U$ 部分用 $\langle U,v\rangle=0$，其余趋零。单个 $z_b$ 用同一式即得
$$
       \|M(f\zeta)\|^2=\|f'\zeta\|^2,\qquad
               \langle U,f\zeta\rangle=f(0).                        \tag{4}
$$
代 $f=e^{-p\lambda}$，用 $(H+p^2)C_p=pU$ 展开平方，得 (1)。

## 从一个等号恢复整个余弦列

记 $F=e^{-p\Lambda}$。对整数 $n\ge1$，双交换子 $[F,[H,F]]=2p^2 F^2$ 在正长度成立，零点对 $z_b$ 无贡献。由多项式恒等式，
$$
   (H+n^2p^2)F^n z_b
       =n F^{n-1}(H+p^2)F z_b-(n-1)F^n H z_b .
$$
在 $\mathcal V^*$ 送 $b\downarrow0$，上节给最后一项趋零。若 (1) 在 $p$ 取等，则 $F\zeta=C_p/a_c(p)$。因 $F U=U$，得到
$$
                  a_c(p)e^{-np\Lambda}\zeta=C_{np}\qquad(n\ge1).
$$
两边除以 $np$，即 $a_c(p)L_r\zeta$ 和 $J_c[\sin(rM)/M]$ 在 $np$ 处的 Laplace 变换相同。两波范数都至多 $C\sqrt r$，后者由质量累计上盖。令 $x=e^{-pr}$，向量值差的 $x^{n-1}dx$ 矩全部消失，多项式稠密，故几乎处处相同。由右连续性得到所有 $r>0$。取一般 Laplace 参数给 $a_c(p)e^{-q\Lambda}\zeta=C_q$，以 $U$ 配对得 $a_c(q)=a_c(p)$。Stieltjes 唯一性即给 (2) 的谱密度。也可把常数密度减去后先乘 $(1+u^2)^{-1}$，由 $q^2$ 在一处的全部导数消去变量 $(1+u^2)^{-1}$ 的各阶矩。

记酉余弦、正弦变换为 $\mathcal C,\mathcal S$，$\gamma=\sqrt{\pi/2}$。第二行等价于
$$
        \gamma J_c\mathcal C f=a_c(p) f(\Lambda)\zeta                \tag{5}
$$
先对区间指示，再对光滑紧窗，由刚得的质量密度给出普通范数延拓。这里既保留上支撑，也保留下支撑。

## 一次旋转传递到正弦

取 $g\in C_c^\infty(\alpha,\beta)$，$0<\alpha<\beta$，令 $f(r)=-\int_r^\infty g(s)ds$。于是 $f$ 在 $[0,\alpha]$ 为常数 $c_0$。$M\mathcal C f=-\mathcal S g$，此式指质量变量乘法。由 $\mathcal J=MS$ 对 $J_t$ 的作用是固定非零常数乘 $M J_w$、对 $J_\ell$ 为零，
$$
          \mathcal J J_c\mathcal C f
                   =\text{固定非零常数}\cdot J_w\mathcal S g .        \tag{6}
$$
$\mathcal J$ 的上支撑局域性给右边支在 $\Lambda\le\beta$。下支撑还须消掉 $c_0$。取光滑紧窗 $\psi$ 在 $[0,1]$ 为一，令 $f_R=f-c_0\psi(r/R)$，$R>\beta$。由 (5)，$J_c\mathcal C f_R$ 在 $\Lambda<\alpha$ 为零。按 02 共同图稠密性，在任一 $L_s,\ s<\alpha$ 中取稠密共同图测试，$\mathcal J$ 作用后仍在 $L_s$，移槽得 $\mathcal J J_c\mathcal C f_R$ 在 $\Lambda<\alpha$ 为零。所减项在作用 $\mathcal J$ 后的费用至多
$$
             2|c_0|\|M J_c\mathcal C[\psi(\cdot/R)]\|
                   \le C|c_0| R^{-1/2}
$$
由 $\rho_c$ 常密度。送 $R\to\infty$，(6) 右端支在 $[\alpha,\beta]$。

由于 $d\rho_2\le d\rho_c$，$J_w\mathcal S$ 在普通 $L^2(dr)$ 有界。对每个开区间由内紧支逼近，分开阈值左右两边，得其与所有长度投影交织（单点可从右连续性处理）。特别对 $W_q=J_w[M/(M^2+q^2)]$ 有 $\Lambda^2 W_q=\partial_q^2 W_q$。按 06 正弦判据得 $Z_X=0$。这一步只使用一次 $\mathcal J$，未要求任一静止角谱投影保持长度带。

[quotient]: ../../20261211-ising-c4-02-entropy/track/quotient.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[slope]: ../../20261211-ising-c4-02-entropy/front/slope.md
[direction]: ../../20261211-conformal-locality/midpoint/direction.md
[energy]: ../../20261211-c4-06-exterior-response/pencil/energy.md
[single]: ../../20261211-c4-06-exterior-response/pencil/single.md
