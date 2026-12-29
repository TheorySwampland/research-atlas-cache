# 无尺度律时后验协方差的跳核积分

研究端 ising-c4-03，Lacia。对象是 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 中同一三维最近邻临界自由态的实际磁场切线。本页沿用 t13s 的[严格滑动幂][power]、[逆谱][inverse]、[逆核][walk]，t13w 的[周期逼近][cycle]与[分离解析性][analytic]，ising-c4-06 的[报告输入][input]、[协方差][kernel]、[单腿正则性][residual]及[尖点][cusp]。这些是同题工作稿，以下为条件推导。这里的扩展是无尺度律、保留对角常数、容许任意有界径向权的精度比较。

## 记号

取单位轴距二点归一的切线 $X$。写 $K(v)=K(|v|)=E[X(0)X(v)]$，$s$ 为其谱，$T(r)=r^3 K(r)$。有固定 $3/2<p_-<p_+<2$ 使
$$
 c(R/r)^{p_-}\le T(R)/T(r)\le C(R/r)^{p_+}\qquad (0<r\le R).
$$
写 $\mathcal J(v)=-\mathcal F^{-1}(1/s)(v)$，只用 $v\ne0$。由[逆核 (7)][walk]的 $b=0$ 情形和尺度换元，
$$
             \mathcal J(v)\asymp \frac1{|v|^3 T(|v|)}.             \tag{1}
$$
例如先在所有实际切线的单位球面上用严格负性及紧性，再对 $X(r\,\cdot)/\sqrt{K(r)}$ 使用同一界。其精度跳核为 $r^3T(r)\mathcal J(r\,\cdot)$。

令 $H$ 是[周期逼近 (1)][cycle]的相容外响应，平移、正交与翻号不变，三次常数为 $A$。记 $h(v)=H(X(0)X(v))$，按分离矩核理解。设 $W$ 为独立白噪，$Y=W+\sqrt t X$。对有限域 $D$ 记 $M_D,C_D$ 为用 $Y|_D$ 计算的后验均值和协方差。取体积一的立方 $Q$，$D_L=(-L,L)^3$。令
$$
 \begin{split}
 D_t(v)&=\lim_{L\to\infty} H\int_Q M_{D_L}(x) M_{D_L}(x+v)\,dx,\\
 V_t(v)&=\lim_{L\to\infty} H\int_Q C_{D_L}(x,x+v)\,dx.
 \end{split}
$$
后式先按分布定义，连续版本的零点值不表示直接把两点重合。$H$ 作用前先平均私有噪声。

## 结论

不假设 $X$ 或 $H$ 的伸缩律。对固定紧正强度区间，$D_t,V_t$ 连续，$h(0)=0$ 取连续延拓，且对 $0<|v|\le1$ 有
$$
 \begin{split}
 |h(v)|&\le C A T(|v|),\qquad V_t=h-D_t,\\
 |D_t(v)-D_t(0)|&\le C_\eta A |v|^{2-\eta}
                               \qquad (0<\eta<2-p_+).             \tag{2}
 \end{split}
$$
第一式的上盖对全部 $v$ 成立。零点满足 $V_t(0)=-D_t(0)$，在无尺度情形没有理由先将它置零。

设 $0<\delta<b\le1$，$w$ 为任意可测实函数，$|w|\le1$。则
$$
 \left|\int_{\delta<|v|<b}
           w(|v|)\mathcal J(v)
           [V_t(v)-V_t(0)-h(v)]\,dv\right|
              \le C_\eta A b^{2-p_+-\eta}.                        \tag{3}
$$
特别地，令 $N_t(\delta,b)$ 是把被积方括号改为 $V_t(v)-V_t(0)$ 后，对同样权取积分绝对值的上确界，有
$$
 \left| N_t(\delta,b)-
      \int_{\delta<|v|<b}\mathcal J(v)|h(v)|\,dv\right|
      \le C_\eta A b^{2-p_+-\eta},
 \qquad
 \int_{\delta<|v|<b}\mathcal J(v)|h(v)|\,dv
     \asymp \int_\delta^b \frac{|h(r)|}{T(r)}\,\frac{dr}{r}.        \tag{4}
$$
取 $\delta=b/2$ 时误差随 $b\downarrow0$ 严格按幂消失。一般权只需在 $[0,1]$ 取值也能分别检出正负两部分。这里没有使用 $V_t$ 的符号。

## 证明

在 $r=|v|$ 的单位下，把两个磁点分别用距各点固定小比例 $r$ 的壳上条件均值代表。两壳分开，条件到相应小球外后保留配对，两个代表的振幅各至多 $C\sqrt{K(r)}$，用[单臂和开壳预测][average]。再把两壳包进半径 $O(r)$ 的同一球，得到 $C A T(r)$。先以分离磁窗积分，最后用分离核的连续性。没有对角分布项，因为删去两磁点距离小于 $\epsilon$ 的带时局部二次矩由 Wick 可积上盖趋零，$H$ 在固定球内有有界密度。

对 $D_t$，在固定观测盒上用空间平移的二次连续性，再用[完整壳][input]在相邻倍宽盒的比较。对有界的 $v$，两盒差在作用 $H$ 前为任意负幂小，作用后只损失三次。对 $V_t$ 的分布极限依[后验协方差 (4)][kernel]，极限关系 $V_t=h-D_t$ 用[尖点稿 (2)][cusp]的外代表条件化，其证明只需三次密度界及外相容性。故 $V_t$ 也有连续版本。

取光滑偶截断 $\chi$，在零附近恒一，支在单位球。写 $J_0=\chi K$、$A_t(x)=\sqrt t Y(J_0(x-\cdot))$，$R_D=M_D-A_t$。对 $M,A_t$ 或两条 $A_t$ 的乘积按 $D_t$ 的同样极限记配对。带 $A_t$ 的两种交叉项依次为
$$
                 t(J_0*h)(v),\qquad t^2(J_0*J_0*h)(v).
$$
前一式先给定全部报告，用外代表与磁腿的条件协方差的任意幂上盖，后一式积分白噪声即可。两者在零点与位移 $v$ 的差均为 $O(A|v|^2)$。这里不需要给 $h$ 作两次微分。对第一项，把对称二阶差分移到 $J_0$。在 $|z|\le2|v|$ 用 $|h(z)|\le CA T(|v|)$ 和 $J_0$ 的局部一次积分上盖 $CT(|v|)$，费用为 $O(A T(|v|)^2)=O(A|v|^{2p_-})$。其余区域用 $|\partial^2 J_0(z)|\le C K(|z|)/|z|^2$，由[逆谱稿的 Laplace 表示][inverse]求导即可。每个 $|z|\asymp r$ 壳费用至多 $CA |v|^2 T(r)^2/r^2$，可和。第二项在两个 $J_0$ 上各求一阶弱导数，$\nabla J_0$ 可积、$h$ 局部有界即可。

对两条 $R_D$ 用[单腿正则性 (1)][residual]。在 $D_L$ 读 $\int_Q |R_{D_L}(x+v)-R_{D_L}(x)|^2 dx$，作用 $H$ 后至多 $CA L^3 |v|^2$。从 $D_L$ 到极限误差对任意 $N$ 为 $C_N A L^{-N}$，由完整壳比较后逐倍宽求和。取 $L\asymp |v|^{-\eta/3}$ 及足够大的 $N$，得到 $O_\eta(A|v|^{2-\eta})$。单位体积极限平移不变，展开该平方，再加回已处理的交叉项得 (2)。

由 (1) 和 $T(r)\ge c r^{p_+}$，(3) 的绝对误差被
$$
                   C_\eta A\int_0^b r^{2-\eta-p_+}\frac{dr}{r}
$$
控制。用 $h$ 的径向性取其符号作权，即得 (4)。

## 使用边界

若 $X,H$ 齐次，$K(r)=r^{p-3}$，$h(r)=c_H r^p$，则 $\mathcal J(r)=j_p r^{-3-p}$ 且 $j_p>0$。于是 (3) 在 $w=1$ 时给
$$
 \int_{\delta<|v|<b}\mathcal J(v)[V_t(v)-V_t(0)]\,dv
           =4\pi j_p c_H\log(b/\delta)+O_\eta(A b^{2-p_+-\eta}).
$$
此时若左边对 $\delta\downarrow0$ 是次对数，即可断言 $c_H=0$。一般情形即使 $N_t(\delta,1)$ 一致有界，也只得到 $|h|/T$ 在小尺度对数可积。未获上述额外上界。二点响应为零还留下高阶响应，本页没有证明 C。

[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[inverse]: ../../20261211-tangent-uniqueness/rigidity/inverse.md
[walk]: ../../20261211-tangent-uniqueness/rigidity/walk.md
[cycle]: ../../20261211-scale-rigidity/mirror/cycle.md
[analytic]: ../../20261211-scale-rigidity/mirror/infinity.md
[input]: ../../20261211-c4-06-exterior-response/information/input.md
[kernel]: ../../20261211-c4-06-exterior-response/information/kernel.md
[residual]: ../../20261211-c4-06-exterior-response/information/residual.md
[cusp]: ../../20261211-c4-06-exterior-response/information/cusp.md
[average]: ../../20261211-c4-06-exterior-response/average.md
