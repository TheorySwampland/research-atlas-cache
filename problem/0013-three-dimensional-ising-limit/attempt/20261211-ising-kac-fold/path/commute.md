# 交换差的次二阶界及物理图范数

固定一条实际磁切线，$\pi$ 为真面律，$A$ 为物理正能量，$P_s=e^{-sA}$，$E_N=\mathbf1_{[0,N]}(A)$，$N\ge1$。内积右槽线性。采用[二次零点 (1)](remainder.md)、[归一外端 (2)](exterior.md)、本端[能带估计 (1)–(6)][weight]、[两位置 (3)–(4)][boost]、t16y [共同代数 (1)–(2)][common]、05 [条件方差 (2)][variance]及 t16w [切向通量 (1)、(5)][flux]的候选输入。记 $L_f=D^* fD$，先取实光滑紧支面权，另许常数。$R(v)=\sum_{i=1}^2\mathcal R_i(v_i)$ 为紧支实速度的切向通量。

## 结论

存在 $\eta>0$ 使
$$
 \boxed{\begin{aligned}
       \|R(v)E_N\|&\le C_v N^{2-\eta},\\
       \|[L_g,L_f] E_N\|&\le C_{f,g} N^{2-\eta},\\
       \|L_f(1+A)^{-1}\|&\le C_f,\\
       L_f\operatorname{Dom} A^2&\subset\operatorname{Dom} A,\qquad
       \|A L_f E_N\|\le C_f N^2 .
 \end{aligned}}                                                     \tag{1}
$$
算子范数均在 $L^2(\pi)$，不截断输出。第二行的符号为 $L_g L_f-L_f L_g$。在证明第一、二行时先按弱式，最后两行使之成为实际算子乘积。取 $g=1$ 得到 $[A,L_f]$ 的结论。若 $f$ 紧支、$g$ 仿射，t16y (1) 的导子在输入能带上仍有同阶延拓，关于仿射的无界 $L_g$ 这里仅按该延拓解释。

## 热连续性给高输出

取 $\nu=1,2$，$q$ 光滑紧支，$0<s\le1$，$0<t\le c s$，$c$ 充分小。记
$$
         B_{t,s} w=\Gamma_\xi(T_{3\nu}(q,t),w(\xi_s)),\qquad
         R_s=\mathcal R_\nu(q)P_s .
$$
$R_s$ 起初用高度 $s$ 的紧支有界读数。则
$$
 \boxed{\begin{aligned}
       \|R_s-B_{t,s}\|&\le C_q s^{-2}(t/s)^\kappa,\qquad
              \|R_s\|\le C_q s^{-2},\\
       \|(1-P_h)R_s\|&\le C_q s^{-2}(h/s)^\zeta,\qquad
                     0<h\le s,\quad\zeta>0 .
 \end{aligned}}                                                     \tag{2}
$$
先核对固定高度。由 [05 条件方差 (2) 的壳证明][variance]，应力壳面积读数 $T=T_{3\nu}(q,t)$ 及其高度导数有
$$
   \operatorname{Var}(\partial_t^j T\mid\xi)
                    \le C_q t^{-4-2j}\qquad(j=0,1).
$$
具体地在 $t$ 附近取固定半径 $c't$ 的分离壳，两片条件相关的上盖核 $(1+|x-y|/t)^{-2p}$ 在水平面上一次范数为 $O(t^2)$，壳代表的上确界为 $C t^{-3-j}$。用 $q$ 的二次范数即得。这里方差是实际读数代表在给定平面后的方差。故由条件 Cauchy，
$$
             \|B_{t,s}\|\le C_q t^{-2},\qquad
                  \|\partial_t B_{t,s}\|\le C_q t^{-3} .
$$
对导数也可先取任意两个高度，将壳代表在同一缓冲内按高度积分。用分离守恒[通量 (5)][flux]还有另一条上盖。切向分部后被积权为 $\partial_a q$，覆盖 $O_q(s^{-2})$ 张半宽 $b s$ 的小片。每片用[归一外端 (2)](exterior.md)，相加得
$$
         \|\partial_t B_{t,s}\|
             \le C_q s^{-2} t^{-1}(t/s)^\kappa .
$$
由 $t=c s$ 的界并向下积分即得 (2) 首行。$R_s$ 有二次连续延拓，且 $R_s=R_{s'}P_{s-s'}$ 对 $s>s'>0$ 成立。确实在 $t\ll s'$ 时可先投影高度 $s$ 的读数到高度 $s'$，由 $B$ 的固定高度范数界传极限。

下面 $h\le t/4$。真面 Markov 性和时间平移给
$$
 \begin{aligned}
   P_h B_{t,s} w
       &= B_{t+h,s+h}w-
          \{P_h(U_t P_s w)-(P_h U_t)P_{s+h}w\},\\
         U_t&=E[T_{3\nu}(q,t)\mid\xi].
 \end{aligned}                                                       \tag{3}
$$
第一项与 $B_{t,s} w$ 的差有范数上盖 $C_q t^{-2}(h/t+h/s)\|w\|_2$。对第一高度用上述 $t^{-3}$，第二高度则将两份远端投至 $s/2$，应用 $\|(1-P_h)P_{s/2}\|\le C h/s$。大括号为同一高度 $h$ 上的条件协方差，由 [05 条件方差 (2)][variance]及谱算术，
$$
 \begin{aligned}
        P_h|U_t|^2-|P_h U_t|^2 &\le C_q t^{-4},\\
        E[P_h |P_s w|^2-|P_{s+h}w|^2]
                      &\le C(h/s)\|w\|_2^2 .
 \end{aligned}
$$
所以大括号的二次范数至多 $C_q t^{-2}\sqrt{h/s}\|w\|_2$。取 $t=c s(h/s)^{1/8}$，$h/s$ 足够小时满足 $h\le t/4$，代回 (2) 首行及 (3)，可取 $\zeta=\min(\kappa/8,1/4)$。$h/s$ 有固定正下界时用 (2) 首行即可。

取 $s=1/N$，$h=1/T$，$T\ge N$，并用 $1-e^{-\lambda/T}\ge1-e^{-1}$ 于 $\lambda\ge T$。于是
$$
           \|(1-E_T)R(v)E_N\|\le C_v N^2 (N/T)^\zeta .             \tag{4}
$$
这一步只在高输出用到热连续性，尚未给全部输出以小量。

## 低输出与共同代数

记 $C_{f,g}$ 为弱交换差，
$$
        \langle w,C_{f,g}u\rangle
             =\langle L_g w,L_f u\rangle-\langle L_f w,L_g u\rangle .
$$
t16y [共同代数 (1)–(2)][common]在正高度预测上给
$$
          C_{f,g}=R(v)+2 Z_W,\qquad
          v=g\nabla f-f\nabla g,\qquad
          W=g(y)f(z)-f(y)g(z)-v(y)\cdot(z-y).                     \tag{5}
$$
先取 $f,g$ 紧支或其中一个为常数。$L_f P_s$ 有界，由[能带 (1)][weight]按谱档求和。故对正高度 $P_s L^2(\pi)$ 的输入，用 (2) 与[二次零点 (1)](remainder.md)可将有界紧支远端的共同代数式传极限。测试端可取任意 $P_{s'}L^2(\pi)$，或直接留正高度紧支读数。因此在 $E_N$ 的输入与 $E_T$ 的测试上，(5) 成立。$R(v)$ 和 $Z_W$ 的各个能带版本由相容的正时间延拓得到。

若 $g=1$，[能带 (6)][weight]给 $\|E_T C_{f,1}E_N\|\le C_f T^{1-\delta_0}N$，$T\ge N$，$\delta_0=(1-\rho)/16>0$。一般紧支 $f,g$ 也有
$$
 \boxed{\qquad
       \|E_T C_{f,g}E_N\|\le C_{f,g} T^{1-\delta_0}N ,
                                      \qquad T\ge N .
 \qquad}                                                            \tag{6}
$$
为核对，记 $a=Dw,\ b=Du$，$\mathfrak h$ 是 07 [联合闭型 (1)–(2)][form]。左边的配对等于
$$
               \mathfrak h(ga,fb)-\mathfrak h(fa,gb) .
$$
确实两项反对称微分的内积相消。由[本端两位置 (4) 的入域证明][boost]，$d(ga)_{yz}=(g(y)-g(z))c_w(y,z)$，其余三项同理。两份位置重合处不带质量。记录微分项与势亦消去。余下的跳项展开，以 $k(y,z)M(dy)M(dz)$ 为积分测度、再取 $E_\pi$，被积式为
$$
     (g(y)f(z)-f(y)g(z))(\bar a_z b_y-\bar a_y b_z).
$$
可先在离对角外展开。在 $|y-z|<l$ 写成两项分别含 $a_z-a_y$ 或 $b_y-b_z$，权用 $\|g\|_\infty|f(z)-f(y)|+\|f\|_\infty|g(z)-g(y)|$ 上盖。由[能带 (2)][weight]及跳能上盖，取两输入范数一得 $C l^{1/8}(T N^r+T^rN)$，$r=(1+\rho)/2$。在其余部分用同稿 (4) 的片估计，每档只用一阶权差，合计 $C l^{-3/4}T^r N^r$。取 $l=T^{-(1-r)}$ 得 (6)，并验证展开的绝对可积性。

任意紧支速度 $v$ 都是有限个紧支权对的 $g\nabla f-f\nabla g$ 之和。先用 $(x\cdot v/2,1)$ 及 $(-v_i/2,x_i)$，再将第二槽的仿射权在第一槽支撑外光滑截断，速度不变。故 (5)–(6) 给
$$
         \|E_T R(v) E_N\|
               \le C_v(T^{1-\delta_0} N+N^{2-\eta_0}).
$$
与 (4) 相接，取 $T=N^{1+\delta_0/2}$，可用
$\eta=\min(\eta_0,\delta_0/2,\zeta\delta_0/2)>0$。这证明 (1) 第一行。再代回 (5) 给第二行及仿射导子的延拓。若只求 (1) 的 $[A,L_f]$，直接用 $v=\nabla f$ 和已有的[能带 (6)][weight]即可。

## 从弱式到有序乘积

最后核对算子域。令 $F_0=E_1$、$F_j=E_{2^j}-E_{2^{j-1}}$，$j\ge1$。由[能带 (1)][weight]和对称性，
$$
   \|F_j L_f (1+A)^{-1}F_k\|
     \le C_f
       \begin{cases}
             2^{-\delta_0 j},&j\ge k+2,\\
             2^{j-k},&j\le k,\\
             1,&j=k+1 .
       \end{cases}
$$
矩阵在两方向的行和均有界，故 (1) 第三行成立。能带截断逼近的极限确为 $D^* fD$，由梯度型的连续性及 $D^*$ 闭性。$f=1$ 时直接按谱即可。

取 $u=E_N u$，$C_{f,1}u$ 已有向量表示。对正高度紧支读数的预测 $w$，
$$
              \langle A w,L_f u\rangle
                   =\langle w,L_f A u+C_{f,1}u\rangle .
$$
用到 $A u$ 仍在同一能带，以及 $L_f$ 在此域对称。这些 $w$ 是 $A$ 的算子核，见 [05 链式稿][chain]，所以 $L_f u\in\operatorname{Dom} A$ 并有该向量等式。以 $F_j$ 分解，$C_{f,1}(1+A)^{-2}$ 范数按 $2^{-\eta j}$ 可和，$L_f A(1+A)^{-2}$ 由第三行有界。用 $A$ 闭性延拓到 $\operatorname{Dom} A^2$，证明末行。于是对 $f,g$ 紧支或其中一枚为常数，$L_g L_f$ 与 $L_f L_g$ 在此域上均有定义，第二行就是它们的差。

[weight]: ../mirror/weight.md
[boost]: ../mirror/boost.md
[common]: ../../20261211-scale-rigidity/traceprobe/common.md
[variance]: ../../20261211-ising-c4-05/boost/potential.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[chain]: ../../20261211-ising-c4-05/energy/chain.md
