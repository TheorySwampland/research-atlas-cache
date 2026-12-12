# 无穷远磁源热流的绝对光向误差

采用[共同算子图 (1)–(8)](source-graph.md)、[高斯重权 (1)–(8)](source-shift.md)、[两份余项 (1)–(3)](source-cost.md)及其候选输入。$X$ 标实际磁切线，$g(r)^2=K_X(r)$ 为磁二点，$K_X(1)=1$。$a>0$，$P=P_1$，$H=A-P\ge0$，$A=D^*D$。在下式中用 $Z=\mathbf P-2ta e_1$ 表[高斯重权稿](source-shift.md)的动量差，
$$
   V=e^{|Z|^2/(8t)}q_{a,t},\qquad
   q_{a,t}=e^{aP-a^2 t}q_{0,t},\qquad
   F=DV,\qquad M=\|F\|^2,\quad E=\|AV\|^2,\quad R=\langle A V,H V\rangle .
$$
$D q_{a,t}$ 是 10 [磁源热流 (3)–(4)][heat]的 $W_{a e_1,t}$。时间 $t$ 属于闭梯度空间上的压缩位置热流。$K_{\rm m}$ 表标记生成元。

## 结论

置 $\delta=2p_*/3>2/3$，$p_*\in(1,3/2)$ 为 t16y [传播稿][spread]的严格自由壁臂幂。全体实际切线上取
$$
    N_X(a)=\frac1{a K_X(a)},\qquad
                    t\ge a^{-2}.
$$
有共同常数使
$$
 \boxed{\qquad
   t M\le C N_X(a),\qquad
   E\le C a N_X(a),\qquad
   R\le C (a\sqrt t)^{-\delta} a N_X(a).
        \qquad}                                                     \tag{1}
$$
故 $1\le t\le2,\ a\to\infty$ 时，
$$
 \boxed{\begin{aligned}
   a^{-1}\|\sqrt{A(A-P)}\,V\|^2
        &\le C a^{2\beta-1-\delta}=o(1),\\
   \big|\,\|D V\|^2-2at\|V\|^2\,\big|
        &\le C a^{2\beta-1-\delta}=o(1).
 \end{aligned}}                                                      \tag{2}
$$
两式及 (1) 亦可去掉高斯重权，即改用 $q_{a,t}$。首行比只按自身能量作归一多保留一份绝对幂，$2\beta-1<1/2<\delta$。在 $|Z|$ 有界处，(1) 二次项估计的是普通质量平方的一份上盖，尚未给出光向极限中内部质量的一致紧性。它也没有把 $N_X(a)$ 换成有界数。

## 先定出第一份代价

由[三份平方 (1)](source-shift.md)，$tM$ 非增。在 $t=a^{-2}$ 按长度单位 $a$ 换元，在切线 $Y=X_{[a]}$ 内，
$$
          V_{a,a^{-2}}^X=\frac a{g_X(a)} V_{1,1}^Y .
$$
此式按同一记录等距识别，见[共同图 (2) 后的换元](source-graph.md#作差后反演)。$A,\mathbf P$ 的因子是 $1/a$，故 $M$ 的因子为 $a/K_X(a)$，$E,R$ 的因子为 $1/K_X(a)$。单位参数的图上盖由[高斯重权 (2)–(3)](source-shift.md)给出，证明 (1) 首项。

以下先取 $a\ge a_0$ 充分大，$1\le t\le2$，写 $N=N_X(a),\ \tau=1-\delta$。由[能量 (8)](source-shift.md)，
$$
   \sup_t M+\int_1^2(\|y F\|^2+\||Z| F\|^2)dt\le C N .
                                                                    \tag{3}
$$

## 高频能量

记
$$
                   U=\sum_i\mathfrak h(y_i F),\qquad
                        \mathfrak h(F)=E .
$$
由[余项 (1)](source-cost.md)，
$$
  |\mathscr I|
       \le C a^\tau(M+\|yF\|^2)+ C a^{-\delta}(E+U).
$$
在[三份平方 (5)](source-shift.md)取 $H=A$，代入同稿 (6)，得到
$$
 E'=-2U+2\mathscr I-\frac1{8t^2}\langle |Z|F,K_{\rm m}|Z|F\rangle
         +2a\langle V,P V\rangle
            +\frac1{2t}\sum_i\langle V,Z_i P_i V\rangle .
$$
$K_{\rm m}$ 项也可写成坐标平方和，因为与动量强对易。最后一项的绝对值至多 $C(\||Z| F\|^2+M)$，由物理谱锥。取 $a_0$ 充分大，吸收 $U$，由 (3) 和一阶积分不等式得到
$$
   \sup_{1\le t\le2} E(t)+\int_1^2 U(t)dt\le C(E(1)+a N).
$$
于是结合[余项 (2)](source-cost.md)，
$$
       \int_1^2(|\mathscr I|+\mathscr N)dt
                            \le C a^\tau N+C a^{-\delta} E(1).
                                                                    \tag{4}
$$
这里 $N\gtrsim a^{2\alpha-1}$，可吸收任意负幂。这个上盖未用 $E$ 的长期行为。再将[三份平方 (1)](source-shift.md)的第二式积分，舍掉负平方，由 (4) 得
$$
             2 E(2)\le (1+C a^{-\delta})E(1)+C a N .             \tag{5}
$$
沿用 $tE$ 而非 $E$，是为了保留跨时间尺度的收缩。

## 迭代

取 $s>0$，在 $s\le t\le2s$ 用长度 $r=s^{-1/2}$，$Y=X_{[r]}$，$u=a/r$。按前述换元，
$$
 \begin{aligned}
    E_X(a,t)&=E_Y(u,t/s)/K_X(r),\\
    R_X(a,t)&=R_Y(u,t/s)/K_X(r),\\
    u N_Y(u)&=a N_X(a)K_X(r).
 \end{aligned}
$$
因此在 $u\ge a_0$ 时，(5) 给
$$
       E_X(a,2s)\le\tfrac34 E_X(a,s)+C a N_X(a)
$$
其中可再增大 $a_0$。当 $1\le a\sqrt t\le 2a_0$，直接以 $t$ 为单位换元，由紧参数图上盖和滑动幂有 $E\le C a N_X(a)$。从任意目标时间往回等分，落到这个范围，再正向迭代，得到 (1) 第二项。

代回 (4)，右端即 $C a^\tau N$。在[三份平方 (1)](source-shift.md)末式中，除这两份误差外，所有项均非正，故
$$
                 2 R(2)\le R(1)+C a^\tau N .
$$
同一换元后，写 $\mathcal R(t)=(a\sqrt t)^\delta R_X(a,t)/(aN_X(a))$，则
$$
              \mathcal R(2s)\le 2^{\delta/2-1}\mathcal R(s)+C
                             \qquad(a\sqrt s\ge a_0).
$$
紧参数端 $0\le R\le2E$。因 $\delta<1$，迭代给 (1) 末项。

## 去掉动量位移

对 $1\le t\le2,\ a\to\infty$，由 (1)，$R/a\le C a^{2\beta-1-\delta}$。由[高斯重权 (3)](source-shift.md)及 $Z$ 矩，$V$ 在 $|Z|\ge a$ 上的 $A$ 图范数比任意固定负幂更小。事实上 $V$ 的四个轴向指数有共同多项式上盖。在 $|Z|<a$ 处 $A\ge P\ge a$，从而
$$
   0\le\langle V,(A-P)V\rangle\le R/a+O(a^{-N_0})
$$
对每个固定 $N_0$ 成立。以 $|Z|\le C_{N_0}\log a$ 再截一次，得到
$$
       |\langle V,(P-2at)V\rangle|
                      \le C_{N_0}(\log a)M/a+O(a^{-N_0}).
$$
用 $\delta<1$ 吸收对数即得 (2)。改用 $q_{a,t}$ 时，乘子 $e^{-|Z|^2/(8t)}$ 保持联合谱，压低 (1) 的所有非负量，且动量尾不增，故同证。

[heat]: ../../../20261211-ising-c4-10-replica-coupling/orbit/heat.md
[spread]: ../../../20261211-scale-rigidity/sphere/spread.md
