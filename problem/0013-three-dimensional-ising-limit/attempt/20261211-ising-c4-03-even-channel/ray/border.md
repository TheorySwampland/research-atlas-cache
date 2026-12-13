# 迹与剪切的混合尺度谱在带边光滑

ising-max-03，Lacia。采用本端[双频率密度 (1)](density.md)、[迹槽 (3)](scalar.md)、[包络](profile.md)，02 [双迹表 (1)][table]、[双迹平均 (1)][trace]，t16w [复扇区 (3)][sector]、[全轨道迹接触 (1)–(4)][mixed]及其上游候选。后四稿 Git blob 依次为 `c904b26063c4`、`a256a3f6eca0`（`b54b64f8`）、`9cf136c57faa`、`7854ceb5deb7`。仍取题定模型的同一回归测度 $m$，$\int b^{\theta/2}dm<\infty$，$0<\theta<1$。无需有限不变概率。

## 联合正性与带边

用 $p,q>0$，$\varepsilon=\pm1$。令
$$
 \begin{gathered}
   L_p=J_\ell[M^2/(M^2+p^2)],\qquad H_X(p,q)=q^{-2}c_X(\nu(-q)L_p),\\
   g_X(p,q)=pqG_X(p,q),\quad
   h_X(p,q)=pqH_X(p,q),\quad
   k_X^{\varepsilon,\varepsilon'}(p,q)
                         =4pqK_X(\varepsilon p,\varepsilon' q).
 \end{gathered}
$$
$G_X$ 是 02 迹表，$K_X$ 是本端双频率核。每一条实际切线上，按索引 $p$ 写第一行、$(q,\varepsilon)$ 写第二行，以下是正半定核
$$
 \boxed{\qquad
       \begin{pmatrix}
         2g_X & h_X\\
         h_X^* & k_X/4
       \end{pmatrix}\ \succeq0 .
 \qquad}                                                            \tag{1}
$$
第一行对两种剪切符号相同。确实在 $\mu(g(\cdot/R))$ 下对 $p L_p$ 以及 $q Z_{\varepsilon q}$ 取普通 Gram 矩阵，$g$ 为任意固定光滑非负非零穿孔环窗。除以 $4\int g(x/R)\tau_X(x)dx$ 再令 $R\to\infty$。02 迹表中所用平面密度为 $8\tau_X$，给左上角的二。其余两项用本端密度及迹槽，单条主项误差相对趋零。由横反射，迹槽的 $H_X$ 关于 $q$ 偶。

记
$$
        h(s)=\int h_X(1,e^s)\,dm(X),\qquad
        \widehat h(\xi)=\int e^{-i\xi s}h(s)\,ds .
$$
则对任意整数 $N,j\ge0$，
$$
 \boxed{\qquad
        |\partial_\xi^j\widehat h(\xi)|
            \le C_{j,N}(1+|\xi|)^{-N} e^{-\pi|\xi|/2}.
 \qquad}                                                            \tag{2}
$$
特别 $h$ 在 $|\Im s|<\pi/2$ 全纯，两条带边的值均为实变量的 Schwartz 函数。这里不能先对 (1) 的三块分别作中心积分。剪切块的正对角恒为 $1/4$，在无穷测度时积分发散。

## 高斯窗的一次幂与二次幂

设 $P(X)$ 如[包络](profile.md)，选 $\delta<1/4$，$\int P^\theta dm<\infty$。$h_X$ 在第一参 $p$ 延拓到右半面，$q$ 保持实正。令 $p=e^{u+i\varphi},\ q=e^v,\ D=\cos\varphi>0$，$|\varphi|<\pi/2$。有
$$
       |h_X(p,q)|\le C D^{-n}e^{\delta|u|}
                                   e^{-c|u-v|}P(X)                 \tag{3}
$$
其中 $c>0$。具体地，令 $l$ 遍历二幂，在 $A_l=\mathbf1_{l<\Lambda\le2l}$ 上
$$
       \|A_l L_p\|\le C D^{-n}l^{-1/2}\langle l\rangle_\delta
                                       P(X)e^{-c_0 D|p|l}.
$$
用 t16w 迹接触稿 (2) 的三半阶尾，在 $|p|l\le1$ 也可直接分成 $-2Z-J_\ell h_p^{\rm rat}$，$h_p^{\rm rat}=p^2/(M^2+p^2)$。尾公式把正实参数换成 $\Re p>0$，原像在 $r>l$ 为常数乘 $(r^{-1}+p)e^{-pr}$，一次变差和除以 $r$ 后的一次积分至多 $C D^{-n}l^{-1}e^{-c_0D|p|l}$。三半阶核的 $\sin(Mr)/(Mr)-\cos(Mr)$ 在小 $Mr$ 有二阶零点，故 $M\le 1/l$ 时分到 $r=1/M$，前段对 $1/r$ 项付常数，后段按振荡分部，$p e^{-pr}$ 项直接付 $1/D$。$M>1/l$ 时用刚才的一次变差。因此质量窗有上盖 $C D^{-n}\min(1,(Ml)^{-1}) e^{-c_0D|p|l}$，指数可取更小。按 02 [质量带包络 (4)][weight]求和即得。全纯性可先在各紧长度段由有理式确定。

每段再乘 $C\sqrt l\min(1,q^2l^2)|p|/q$，换变量 $l'=|p|l$。若 $q\le|p|$ 用二次上盖，若 $q>|p|$ 以 $|p|/q$ 为界分段，至多付 $(q/|p|)^\delta$ 再乘 $|p|/q$。这证明 (3)。式中 $n$ 可以逐式增大。

取实 $r,\xi$，在两个对数参数 $u,v$ 上分别用高斯窗 $e^{-u^2},e^{-(v-r)^2}$。记
$$
   I_X(r,\xi)=\iint e^{-u^2-(v-r)^2}e^{i\xi(u-v)}
                                    h_X(e^u,e^v)\,du\,dv .
$$
允许窗各自再乘任意固定多项式 $P_1(u),P_2(v-r)$。对第一变量移线至 $\Im u=\operatorname{sgn}(\xi)(\pi/2-(1+|\xi|)^{-1})$，由 (3) 得
$$
        |I_X|\le C (1+|\xi|)^n e^{-\pi|\xi|/2}
                                          e^{-c'|r|}P(X).           \tag{4}
$$
与 (1) 的 Cauchy 不等式合用。记 $G_X^\circ,K_X^\circ$ 是两个对数窗各自乘 $e^{-i\xi u},e^{-i\xi v}$ 后在 $g_X,k_X^{+,+}$ 上的二次型。于是
$$
          |I_X|^2\le\tfrac12 G_X^\circ K_X^\circ .
$$
t16w 复扇区 (3) 对 $K_X^\circ$ 的一个变量作上述移线给 $K_X^\circ\le C(1+|\xi|)^n e^{-\pi|\xi|/2}$，一致于实平移 $r$。另一方面
$$
       \int G_X^\circ dm\le C_N(1+|\xi|)^{-N}e^{-\pi|\xi|/2}
                                         \qquad\text{对每个 }N.
$$
由 02 双迹平均 (1)，这是对具有全部多项式矩的正测度 $d\sigma(\omega)$ 积分，权为 $1/\cosh(\pi\omega/2)$ 乘一份以 $\pm\xi$ 为心的高斯及多项式。用 $|\xi|\le|\omega|+|\omega\mp\xi|$，多项式与偏离中心的指数都可吸收。换序先用 $G_X$ 的正性和可积对角。故
$$
      \int |I_X|^2dm\le C_N(1+|\xi|)^{-N}e^{-\pi|\xi|}.
$$
以 $\int P^\theta dm<\infty$ 在 (4) 取 $\theta$ 次幂积分，再在中心上用 Hölder，$1=\theta/(2-\theta)+2(1-\theta)/(2-\theta)$。两种上盖花费的每次幂指数恰好相同，得
$$
 \boxed{\qquad
    \int |I_X(r,\xi)|dm(X)
       \le C_N(1+|\xi|)^{-N}e^{-\pi|\xi|/2} e^{-c''|r|}.
 \qquad}                                                            \tag{5}
$$
$r$ 只在高斯平移位置出现。未对纯剪切核本身作无穷平均。

## 撤窗及一份有号测度

单位换算给 $\int h_X(e^u,e^v)dm=h(v-u)$。按 (3) 在实轴、$P\in L^1$，上面高斯积分可作普通换序。把 (5) 对全部 $r$ 积分，相当于撤掉第二窗，第一窗对 $u$ 积为常数 $\sqrt\pi$，故给 (2) 的 $j=0$。其余阶在两窗中插入 $(u-v)^j$，按 $u,v-r,r$ 展开，$r$ 的多项式由指数吸收。闭带结论由 Fourier 反演。

令 $D_1$ 是 t16w 迹接触稿 (4) 的有号有限测度。于是
$$
       h(s)=e^{-s}\int(\cos(e^s x)-1)D_1(dx),
$$
由其绝对矩和 Fourier 式有
$$
 \boxed{\quad
      \int |x|^{1+i\xi} D_1(dx)
             =-\frac{2\Gamma(2+i\xi)\cosh(\pi\xi/2)}{\pi}\,
                                      \widehat h(\xi) .
 \quad}                                                            \tag{6}
$$
取 $q=e^s$，积分 $\int_0^\infty(1-\cos q)q^{-2-i\xi}dq$ 由一次分部及 Gamma 反射公式为 $\pi/(2\Gamma(2+i\xi)\cosh(\pi\xi/2))$，可先在 $0<\Re(1+i\xi)<1$ 后延拓。Fubini 用 $\int |x|\,d|D_1|<\infty$。由 (2) 和 Stirling 估计，(6) 右侧也有带边的任意多项式余量。因此 $|x|D_1(dx)$ 在 $\log|x|$ 轴的推前有密度，在宽度 $\pi/2$ 的上下半带内全纯且两条带边为 Schwartz 函数。这里仍未得到有号测度为零。

[table]: ../../20261211-ising-c4-02-entropy/beam/table.md
[trace]: ../../20261211-ising-c4-02-entropy/beam/trace.md
[sector]: ../../20261211-conformal-locality/ray/sector.md
[mixed]: ../../20261211-conformal-locality/ray/mixed.md
[weight]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
