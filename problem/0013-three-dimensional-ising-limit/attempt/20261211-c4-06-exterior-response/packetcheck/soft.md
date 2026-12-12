# 交叉密度读出低质量剪切与零参数波

Lacia，ising-06。采用[两调和参数 (1)–(8)](mixed.md)及其中引用的 08 [完全对称余项 (1)](../../20261211-ising-c4-08-even-spectrum/permutation.md)的候选输入。固定一枚实际切线，不用伸缩不变测度。对所有非零参数，以下关系保留横位置的符号。最后处理 $N_r=\nu(r)Z$，这是原始泄漏所在的向量。

## 两条剪切读数

沿用 $d=r-t$，$s=r+t$，$\sigma=\operatorname{sgn}x$，$x\in E=\mathbb R^\times$，$M$ 为质量，$J_t,J_w$ 是两个固定剪切嵌入，$J_t$ 的下标并非本页变化的参数 $t$。写
$$
   a_{r,t}(x)=\frac12\left\langle
       (J_t+i\sigma J_w)[M^3 e^{-M|x|}],\ \nu(r) Z_t\right\rangle ,
      \qquad \nu(r)=1-G(e^{irx}).
$$
第一槽反线性。$a$ 是质量很低时的剪切配对的一份 Laplace 积分，不把质量测度写成 Lebesgue 测度。记 $\tau_{r,t}(x)dx=rt\langle Z_r,\mu_X(dx)Z_t\rangle$，$B_{r,t}$ 和 $\Omega_{r,t}$ 同[混合核 (1)](mixed.md#混合核)。当 $rt\ne0$ 时，
$$
 \boxed{\begin{aligned}
        \tau_{r,t}&=B_{r,t}+(d-i\partial_x)^2\Omega_{r,t},\\
       \frac t r a_{r,t}&=B_{r,t}+(s-i\partial_x)^2\Omega_{r,t}.
 \end{aligned}}                                                     \tag{1}
$$
于是
$$
 \boxed{\qquad
       \langle Z_r,\mu_X(dx)Z_t\rangle/dx
          =r^{-2}a_{r,t}(x)-\frac4r(r-i\partial_x)\Omega_{r,t}(x).
       \qquad}                                                       \tag{2}
$$
式 (1) 不在 $r=t$ 或 $r=-t$ 处作除法。由 (1) 也有
$$
   (s-i\partial_x)^2\tau_{r,t}
     =4t(r-i\partial_x)B_{r,t}
                     +\frac t r(d-i\partial_x)^2 a_{r,t}.
$$

**证明。** 用[混合核的三参数记号](mixed.md#三参数的统一复邻域)。其 (5) 给
$$
        (s-q)^2 H(r,t,q)=\frac t r q^2\Delta(q,t,r).
$$
$\Omega_{r,t}=-\mathcal F^{-1}H$，约定 $q$ 的逆变换用 $e^{-iqx}$。在 $E$ 上，
$$
 \begin{aligned}
    -\mathcal F^{-1}\!\left[q^2 K(q,t,r)\right]&=a_{r,t},\\
    -\mathcal F^{-1}\!\left[q^2\int G_M(q,t,r)dD_X(M)\right]
                                                  &=\frac r t B_{r,t}.
 \end{aligned}
$$
第一式用 $K(q,t,r)=\langle Z,\nu(r)Z_t\rangle-\langle v_q,\nu(r)Z_t\rangle$。常量项经 $q^2$ 后只在零点。$q^2v_q$ 的两行系数是 $q^4/(M^2+q^2)$ 和 $-Mq^3/(M^2+q^2)$，逆变换在 $E$ 上分别为 $M^3e^{-M|x|}/2$ 及其 $-i\sigma$ 倍。这两个实系数在第一槽，复逆变换后写成第一槽向量时系数须共轭，因此是 $J_t+i\sigma J_w$。可先限质量紧带，去带前用 $\|v_q\|\le C\sqrt{|q|}$ 和测试迅降，去带后用指数上盖。第二式直接代入
$$
   G_M(q,t,r)=\frac{M^2 r^2(M^2+rt+q(t-r))}
                   {4(M^2+q^2)(M^2+t^2)(M^2+r^2)} .
$$
逆变换后分子含 $M^2+rt+i\sigma M(r-t)$，和 $B_{r,t}$ 相同，前置 $r^2$ 替换其 $rt$。这证明 (1) 次行。两式相减给 (2)。

## 大位置的半阶改进

令 $R=|x|$，$m=\min(|r|,|t|)$，$D=\max(|r|,|t|)$，$L=\log(2+DR)$。若 $mR\ge1$，则对任意整数 $j\ge0$ 有
$$
 \boxed{\quad
    \left|\frac t r\partial_x^j a_{r,t}(x)\right|
       \le C_j R^{-4-j} L^j
                \left(1+\min\left(L^2,\frac{D^2}{(r-t)^2}\right)\right).
       \quad}                                                       \tag{3}
$$
$r=t$ 时只取 $L^2$。特别固定不同的 $r,t$，$a_{r,t}=O_{r,t}(R^{-4})$，相同参数时为 $O_r(R^{-4}L^2)$。只用 $\|\nu(r)Z_t\|$ 和剪切质量测度，上盖是 $O_{r,t}(R^{-7/2})$。

先在 $R=1$ 取[混合稿 (2)](mixed.md#混合核)的估计。令
$$
    U=\min\big(L^2/D^2,(r-t)^{-2}\big).
$$
式 (1) 次行中三份 $\Omega$ 在 $j$ 阶位置导数下的总上盖为 $C_j L^j (D+L)^2 U$。$B_{r,t}$ 的各阶上盖由 $|b_r|,|b_t|\le1$ 给出，故得 (3)。一般 $R$ 的换元为
$$
       a^{\,\sigma_{\log R}X}_{Rr,Rt}(u)=R^4 a^X_{r,t}(Ru).
$$
用[单纤维换单位](../limit/fiber.md#变更单位)，两剪切嵌入及调和波各付 $\sqrt R$，质量三次幂付 $R^3$。在 $u=\pm1$ 的固定邻域求导即可。下文同样有
$$
 \begin{aligned}
  \tau^{\,\sigma_{\log R}X}_{Rr,Rt}(u)&=R^4\tau^X_{r,t}(Ru),&
  B^{\,\sigma_{\log R}X}_{Rr,Rt}(u)&=R^4 B^X_{r,t}(Ru),\\
  \Omega^{\,\sigma_{\log R}X}_{Rr,Rt}(u)&=R^2\Omega^X_{r,t}(Ru).
 \end{aligned}                                                       \tag{4}
$$
末式可从 $H$ 的定义换元，或由 (1) 首行及 (6) 的无穷端衰减唯一确定。这里 (6) 指[混合核的粗复上盖](mixed.md#反演与除去两次参数差)。

## 正的压力差平方

以下 $r,t$ 留在固定的 $I\Subset\mathbb R^\times$，$R\to\infty$，$L_0=\log(2+R)$。以 $Y_r=r Z_r$ 记
$$
   \gamma_{r,t}(x)\,dx=
      \frac12\left\langle\frac{Y_r-Y_t}{r-t},\,
                             \mu_X(dx)\frac{Y_r-Y_t}{r-t}\right\rangle .
$$
$r=t$ 时取强导数，两端均按离零位置窗解释。它有非负实解析密度。对实部有一致关系
$$
 \boxed{\quad
     \Re\!\left(\frac t r a_{r,t}(x)\right)
       =\tau_X(x)-(r+t)^2\gamma_{r,t}(x)
                          + O_I(R^{-5} L_0^4).
       \quad}                                                       \tag{5}
$$
这里 $\tau_X(x)=\int M^3e^{-M|x|}dD_X(M)/8$。特别高低两端的剪切配对实部受同一上盖 $\tau_X$ 控制。两条特殊线给出
$$
 \begin{aligned}
       a_{r,-r}&=-\tau_X+O_I(R^{-5}),\\
       a_{r,r}&=\tau_X-2r^2 E_r+O_I(R^{-5}L_0^4),
 \end{aligned}                                                       \tag{6}
$$
其中 $E_r(x)dx=\langle\partial_r Y_r,\mu_X(dx)\partial_r Y_r\rangle$。第二行保留复读数，因 $\Omega_{r,r}$ 为实，唯一可能的虚部来自一次位置导数，在所列误差内。

**证明。** 由 (4) 和混合核 (2)，任意固定 $a,b,c\ge0$，
$$
       |\partial_r^a\partial_t^b\partial_x^c\Omega_{r,t}(x)|
                    \le C_{I,a,b,c}R^{-4-c} L_0^{2+a+b+c}.
$$
用 (1) 首行及共轭对称得到
$$
 \begin{split}
     d^2\gamma_{r,t}
        ={}&\tfrac12(B_{r,r}+B_{t,t})-\Re B_{r,t}
                 -d^2\Re\Omega_{r,t}-2d\Im\Omega_{r,t}'\\
           &+\Re\Omega_{r,t}''-\tfrac12(\Omega_{r,r}''+\Omega_{t,t}'').
 \end{split}
$$
上标撇号表示 $\partial_x$。首两项之和为 $|b_r-b_t|^2/2$ 的带权积分，因 $|b_r-b_t|\le C_I |d| M$，其模至多 $C_I d^2 R^{-6}$。$\Im\Omega_{r,r}'=0$，故含一次位置导数的一项至多 $C_I d^2 R^{-5}L_0^4$。最后两项由混合差商至多 $C_I d^2 R^{-6}L_0^6$。这里 $|d|$ 小时沿同号紧段微分，$|d|$ 有正下界时直接用未微分的估计即可。因此即使 $r=t$，
$$
             \Re\Omega_{r,t}=-\gamma_{r,t}
                                      +O_I(R^{-5}L_0^4).
$$
再用 (1) 次行，$B_{r,t}=\tau_X+O_I(R^{-5})$，便得 (5)。$t=-r$ 时一次导数项精确消失，$t=r$ 时 $\Omega_{r,r}$ 为实，两式给 (6)。

(5) 还同时约束任意有限表 $r_i$。例如对 $r_i+r_j\ne0$ 的实参数表及 $\sum_i c_i=0$ 的实数有
$$
  \sum_{i,j}c_i c_j
   \frac{(r_i-r_j)^2}{(r_i+r_j)^2}
       \left(\tau_X-\Re\left(\frac{r_j}{r_i}a_{r_i,r_j}\right)\right)
              \le O_{r,c}(R^{-5}L_0^4).
$$
确实将 (5) 代入，主项等于 $-\langle\sum_i c_iY_{r_i},\mu_X(dx)\sum_j c_jY_{r_j}\rangle/dx$。此处每一个剪切读数来自同一份真实输出，不能独立选择符号或权重。

## 去掉一个调和参数

取 $r\ne0$，$N_r=\nu(r) Z$，其中 $Z=J_t1$ 按正长度表示。则
$$
 \boxed{\quad
    \langle Z_r,\mu_X(dx)Z\rangle
      =r^{-2}a_{r,0}(x)\,dx
      =\frac{1}{2r^2}
         \big\langle (J_t+i\sigma J_w)[M^3e^{-M|x|}],N_r\big\rangle\,dx .
     \quad}                                                        \tag{7}
$$
在 $|r|R\ge1$ 下对任意 $j\ge0$，
$$
 \boxed{\quad
      |\partial_x^j a_{r,0}(x)|
         \le C_j |r|^{1/3}R^{-11/3-j}\log^j(2+|r|R).
      \quad}                                                       \tag{8}
$$
这比单用 $N_r$ 范数得到的 $C_j |r|^{1/2}R^{-7/2-j}$ 在大尺度上提高了六分之一次幂，并且取 $j=0$ 没有对数。

证明 (7) 时令 (2) 中的 $t\to0$。在任一离零位置紧窗，左侧测度的配对收敛，因为 $Z_t-Z=-v_t$ 在正长度上有普通范数上盖 $C\sqrt{|t|}$，右侧 $a_{r,t}\to a_{r,0}$ 也由同一事实得到。余下两份 $\Omega$ 按[粗复上盖 (6)](mixed.md#反演与除去两次参数差)和 Cauchy 均为 $O_{r,K}(\sqrt{|t|})$。于是 (7) 成立。

为证 (8)，对每一固定的 $t$ 有
$$
      |\partial_x^j(a_{r,0}-a_{r,t})|
                    \le C_j \sqrt{|t|}\,R^{-7/2-j}.
$$
这只需 $\|v_t\|\le C\sqrt{|t|}$ 及真实剪切质量线性上盖。现在对 $|r|R\ge8$ 的待估点选择
$$
         |t|=|r|^{2/3}R^{-1/3}.
$$
此时 $|t|\le |r|/2$ 且 $|t|R\ge1$，所以 (3) 给 $C_j |r/t|R^{-4-j}L^j$。与前一估计相加得 (8)。所取 $t$ 只为在该点优化上盖，未对选取公式求导。其余 $1\le |r|R\le8$ 用 $N_r$ 的平方根上盖即可。

## 一零槽的矩与小频率

记 $d\zeta_r=\langle Z_r,\mu_X(dx)Z\rangle$。对 $1<\alpha<8/3$，
$$
       \int_E |x|^\alpha\,d|\zeta_r|
                                \le C_\alpha |r|^{1-\alpha}.
$$
在 $R\ge1/|r|$ 用 (7)–(8)，在 $R<1/|r|$ 用[一次密度 (1)](density.md#结论)的 $C R^{-2}$ 上盖及 Cauchy。后一上盖在 $Z$ 上也成立，由位置紧窗上 $Z_t\to Z$ 取极限。于是对 $|q|\le |r|$，
$$
  \boxed{\quad
      \langle Z_r,\nu(q)Z\rangle
          =\tfrac12 q^2\langle\Lambda Z_r,\Lambda Z\rangle
                       +O(|r|^{-5/3}|q|^{8/3}).
       \quad}                                                       \tag{9}
$$
此处 $\langle\Lambda Z_r,\Lambda Z\rangle$ 只指二次位置矩的配对。沿长度二幂段，$Z_r$ 的长端有指数上盖，短端用 $Z$ 的 $s^{-1/2}$ 上盖，所以绝对可和。用质心减去一次项，在 $R\le 1/|q|$ 对指数余项用 $C|q x|^3$，外侧用 $C|q x|^2$，分段代 $C\min(R^{-2},|r|^{-5/3}R^{-11/3})$ 即得 (9)。由此保留端点幂次，无需假设 $8/3$ 次绝对矩存在。

**范围。** 以上是交叉密度与真实剪切方向的积分配对。在 (7)–(9) 中仍保留 $N_r$，没有从这些上盖推出原始泄漏为零。

