# 同一磁波的两份单侧制备与移动切口

ising-max-10，Lacia。沿用[能带等距 (3)–(5)](isometry.md)（6b7f8eaf）、[局域磁波 (1)](packet.md)（f4c658e2）的模型与候选输入。采用 t16w [单磁质量 (1)][mass]（5064b929）与[远尾 (3)][far]（9f2d2468，Git blob 441b5085）、02 [逐切线剖面 (1)][orbit]（bd98dc04）所用实网。两份单侧变换的启发见 03 [两岸磨光][common]。本页构造一组有显式余项的磁波。未用反演或伸缩不变。

## 一组标量乘子

固定 $\lambda>0$，取非负光滑概率密度 $\eta$ 紧支于 $(1,2)$。对正轴取
$$
          F(z)=\int \eta(q)\exp[-\lambda(z+q)^{1/3}]\,dq .
$$
立方根取主支。两岸在正轴完全相同。存在实 Schwartz 密度 $d$ 支于 $[1,\infty)$，使
$$
 \boxed{\begin{aligned}
       F(z)&=\int_1^\infty\frac{d(t)\,dt}{t+z}\quad(z\ge0),
        &|d(t)|&\le C e^{-c t^{1/3}},\\
       F(z)&=\int f_\pm(s)e^{isz}\,ds,\qquad
          \operatorname{supp}f_\pm\subset\{\pm s\ge0\},
        & |f_\pm^{(j)}(s)|&\le C_j e^{-c_j/\sqrt{|s|}}
                              \quad(0<|s|\le1).
 \end{aligned}}                                                       \tag{1}
$$
确实绕负实裂口的 Cauchy 公式给 $d(t)=-\Im F(-t+i0)/\pi$，大弧因 $\cos(\pi/3)>0$ 消失。卷积 $\eta$ 使密度光滑，在无穷每阶快降。因 $F$ 在正轴快降，依次展开预解给 $\int t^j d(t)dt=0$，每次余项由下一绝对矩控制。记 $D(s)=\int e^{ist}d(t)dt$。从 $j$ 阶导数的指数中减去 $k-1$ 次 Taylor 多项式，得
$$
        |D^{(j)}(s)|\le C_j^{k+1}|s|^k(k!)^2 .
$$
这里用了 $\Gamma(3k+3j+3)/k!$ 的上盖。选 $k=\lfloor c_j/\sqrt{|s|}\rfloor$。于是 $f_\pm(s)=\mp i\mathbf1_{\{\pm s>0\}}D(s)$ 均为 Schwartz，半轴上先加微小指数阻尼再去掉即得 (1)。

特别对 $|\sigma|\le1$，
$$
   e^{-i\sigma z}F(z)=
       \int_1^\infty\frac{e^{i\sigma t}d(t)}{z+t}\,dt+
            O\!\left((1+z)^{-1} e^{-c/\sqrt{|\sigma|}}\right)
                                \qquad(z\ge0).                       \tag{2}
$$
差是 $-i\int_0^\sigma e^{-i(\sigma-s)z} D(s)\,ds$，大 $z$ 时分部一次。$\sigma=0$ 时误差取零。

## 物理单位

固定题定实际切线 $U$，允许随序列变动。用 $(u,v,y)=((t-x)/\sqrt2,(t+x)/\sqrt2,y)$ 及相位 $a_U u+b_U v-p_2 y$，沿用[局域稿](packet.md)的载频 $-N$。取
$$
       N\to\infty,\qquad N^{1/3}\le D_0\le\sqrt N,\qquad
                     \tau=N/D_0^2 .
$$
这里 $D_0$ 是质量单位。取 $V=U_{1/D_0}$ 后作光向推进，坐标和动量为
$$
    (s,q,l)=(u/\tau,Nv,D_0 y),\qquad
       (a,b,k)=(\tau a_U,b_U/N,p_2/D_0),\qquad
          2ab=M^2+k^2,\quad M=\mu/D_0 .
$$
其中 $p_1=(a/\tau-Nb)/\sqrt2$。在 $V$ 的标架，谱为 $db\,dk\,d\rho_V(M)/b$。t16w 磁质量稿的两个零坐标各除以 $\sqrt2$，故 $4ab$ 相应改为 $2ab$。

固定实空间窗 $\psi\in C_c^\infty((-w_0,w_0)^2;\mathbb C)$，非零。令 $b_0=\sqrt2$，$0\le\chi\le1$ 为 $b_0$ 附近恒一的正半轴紧支光滑截断。定义
$$
 \begin{gathered}
        L_N(b,k)=\sqrt{ND_0}\,\widehat\psi(-N(b-b_0)/\sqrt2,D_0 k),\\
        z_N=\chi(b)L_N(b,k)\,J_V[F(M^2/(2b_0))],\qquad
                Z_N=z_N/\|z_N\| .
 \end{gathered}                                                       \tag{3}
$$
范数上下盖为正，常数允许依赖 $F,\psi$。由质量累计与 $\rho_V([0,L])\asymp h_V(L)^2$ 及 $db/b$ 在截断内的双向界即得。以后 $\partial=\omega_{Z_N}-\omega$。

## 一侧制备

对 Schwartz 函数 $f$，在 $V$ 的单位取局域磁场的时空涂抹
$$
    A(f)=\int f(s)\,\frac{\sqrt2}{\sqrt{ND_0}}\,
       e^{-ib_0 q}\psi(\sqrt2 q/N,l/D_0)\,
                    \phi_V(s,q,l)\,ds\,dq\,dl .
$$
于是 $A(f)\Omega=L_N J_V[\widehat f(a)]$，时间变换取正相位。对任何有界 Schwartz 族及任意 $\kappa<1/2$，
$$
    \boxed{\quad
     \|(A(f)^*A(f)-\|A(f)\Omega\|^2)\Omega\|
                  \le C_\kappa N^{-\kappa}.
         \quad}                                                       \tag{4}
$$
为核对各向宽度，在 $a,N(b-b_0),D_0 k$ 三个转移坐标按尺度 $B\ge1$ 作光滑平台截止。$B\le c N$ 时，磁点可先换成能带等距稿 (3) 所用的平台元，$b$ 转移严格为正，$|\Delta a|+|\Delta k|\le C B$。两枚积的真空腿支在 $a\le CB,\ b\le CB/N$。于该稿 (3) 取 $S=\sqrt N,E=CB$，适用上界。时空核在每个 $s$ 的 $(q,l)$ 二次范数是固定模板二次范数乘共同常数，在 $s$ 上任意次快降，截止不破坏此上盖。因此左端的截止版本至多 $C_\kappa N^{-\kappa}(1+B)^C$。相邻二幂截止相减时一枚核在模板变量上有任意次 $B^{-1}$，可吸收所有幂。$B\ge c N$ 后直接用光滑能量图界，实际 Schwartz 半范数比模板至多多付 $N$ 的固定幂，仍可吸收。求和即得 (4)，输出也在所用截断带内。对 $\|A(f)\Omega\|$ 的共同上盖还可直接用单磁谱。

$A(f_\pm)\Omega$ 与 $z_N$ 的差为 $O(N^{-1}+D_0^{-2})$。在 $\chi=1$ 的邻域用 $F$ 正轴的导数快降，$a$ 与 $M^2/(2b_0)$ 的差至多 $C(|b-b_0| M^2+k^2)$。邻域外 $L_N$ 快降，$b\downarrow0$ 处先对质量积分，$\widehat f(a)$ 的快降给平方积分上盖 $C b^{\delta_-}$，可积。由同一估计，从 $f_\pm$ 切掉 $|s|<\xi$（光滑过渡至 $2\xi$）只多付 $O(e^{-c/\sqrt\xi})$，且新核在 Schwartz 有界集，$0<\xi\le1/4$。

因此在 $U$ 的物理楔上有
$$
 \boxed{\begin{aligned}
       \|\partial\|_{\{u<c,\ v>w_0\}}
             &\le C\left(N^{-1/4}+e^{-c_1\sqrt{\tau/|c|}}\right),\\
       \|\partial\|_{\{u>-c,\ v<-w_0\}}
             &\le C\left(N^{-1/4}+e^{-c_1\sqrt{\tau/|c|}}\right),
                         \qquad |c|\le\tau/8 .
 \end{aligned}}                                                       \tag{5}
$$
$c=0$ 取指数项零。第一式用 $f_+$，$\xi=2|c|/\tau$，故 $A$ 在对楔。第二式用 $f_-$。可先在 $s$ 无穷端截断，按 Schwartz 收敛撤去。按[极截断](isometry.md#局域收缩)，以 $\|z_N\|$ 除 $A$ 后把模截在一，(4) 和真空腿误差控制截断差及 $1-C^*C$ 的真空腿，$C$ 是同楔收缩。对楔测试与 $C$ 交换即可。$\xi=0$ 可由极限或楔内逼近使用。此处只取 $\kappa=1/4$。同一证明容许把两个 $v$ 阈值向外退。

## 移动切口的弯曲

取 $g\ge0$ 光滑有界，$g=0$ 于 $|y|\le Y$，$Y\ge 2w_0$，$\|g\|_\infty\le B$，$D_0 Y\ge1$。对[斜光线稿 (1)](slit.md)的弯右楔有
$$
 \boxed{\quad
       \|\partial\|_{\mathcal R(c,w_0,g)}
        \le C\left(
             N^{-1/4}+e^{-c_1\sqrt{\tau/|c|}}
                    +\sqrt{\frac{N B}{(D_0Y)^3}}\right)
                            \qquad(|c|\le\tau/8).
        \quad}                                                       \tag{6}
$$
左楔按同几何反向，用相反的剖面酉及 (2) 的另一符号。只须在 (5) 之外估计共轭酉改变 $Z_N$ 的普通范数。将切口移回零，输入变为 $e^{-i\sigma a} Z_N$，$\sigma=c/\tau$。以 $e^{-i\sigma M^2/(2b_0)}$ 替代相位，误差 $O(N^{-1}+D_0^{-2})$。再按 (2)，可在普通范数下将内部波替成
$$
              J_V\left[\int_1^\infty
                     \frac{e^{i\sigma t}d(t)}{t+M^2/(2b_0)}dt\right]
$$
而只多付所列指数项。所有普通误差用酉与恒等之差范数至多二处理，先不乘 $B$。

对这份内部波，剖面位置概率 $\mu_{\rm int}$ 在 $|x|\ge D_0 Y/2$ 的质量期望至多 $C(D_0Y)^{-3}$。逐 $t$ 用远尾 (3) 的一次预解，取参数 $\sqrt{2b_0t}$，积分用 $\mu_{\rm int}(\cdot)^{1/2}$ 的三角不等式，参数增长仅多项式。外横坐标 $i\partial_k$ 支在 $[-D_0w_0,D_0w_0]$。在新单位剖面荷是
$$
          N b\int g((i\partial_k+x)/D_0)\,\mu_{\rm int}(dx).
$$
$b$ 在固定紧段。因此其期望至多 $C NB/(D_0 Y)^3$。由 $|1-e^{is}|^2\le 2|s|$ 即得 (6)。该证明在切口移动时仍只需正实预解的远尾上盖。若先用 $\|(1-e^{i\sigma a})Z_N\|=O(|\sigma|)$，此后的裂口延拓会丢失可和精度。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[far]: ../../20261211-conformal-locality/escape/far/analytic.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[common]: ../../20261211-ising-c4-03-even-channel/cone/common.md
