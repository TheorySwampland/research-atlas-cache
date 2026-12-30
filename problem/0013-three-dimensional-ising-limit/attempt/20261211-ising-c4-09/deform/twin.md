# 只看一条真实短键的归一速度

采用[热方向](thermal.md)与[局部速度](local.md)的原格记号。另用 t13w 的[多盒式 (1)–(3)](../../20261211-scale-rigidity/response/addition.md)、t13s 的[热秩一 (3)](../../20261211-tangent-uniqueness/thermal/rank.md)、[磁首项及全律恢复 (1)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)、[热二点 (4)](../../20261211-tangent-uniqueness/thermal/charge.md)。均按候选输入使用。以下端点、格距与场单位的顺序是固定的。

## 一份原格检验

固定一枚非负非零磁化探针，以其方差一选择 $u_R\asymp1/g_R$，$R$ 为任意正实格宽分母。取任意非负非零实光滑紧支体窗 $v$，令 $w_R$ 为在格胞上积分再乘 $u_R$ 的磁权。固定短键 $e=\{0,e_1\}$ 及 $\varepsilon=\sigma_0\sigma_{e_1}$。取
$$
       d=\lceil R^2\rceil,\qquad L_*=\lceil e^{\sqrt R}\rceil,
           \qquad x=L_* e_1,\qquad y=x+d e_1,
       \qquad W=\sigma(\tau_x w_R+\tau_y w_R).
$$
$\tau$ 是格上平移。两份窗使用同一份自旋，所有背景场只作指数重权。定义
$$
   B_R(t;v)=\frac{E_{tW}\varepsilon-E_0\varepsilon}
                          {E_{tW}\sigma_0},\qquad
   P_R(v)=\frac{B_R(1;v)}{B_R'(0;v)}.                               \tag{1}
$$
分母在原点按解析延拓，$B_R'(0;v)=
\operatorname{Cov}_0(\varepsilon,W^2)/(2E_0[\sigma_0 W])$。这是[删键输运 (8)–(9)](transport.md)的一条固定短键。沿任何取得归一磁切线 $X$ 的列，
$$
             \boxed{\qquad P_R(v)\longrightarrow
                                 \frac{Q_X(v)}{\int v}.\qquad}      \tag{2}
$$
$Q_X$ 用磁首项稿的实源归一，$D Q_X(0)[v]=\int v$。特别地只要对上述每个 $v$ 有 $P_R(v)$ 的全实宽度极限，就能推出 Comparator C。反向亦成立。这个等价条件并未证明原格上 $P_R(v)$ 已经收敛。

## 两个嵌套的距离

记 $U=\sigma(w_R)$，$F_t=e^{tU}/E e^{tU}$。以 $\ell$ 和 $L$ 分别表示原格磁与热首项，置
$$
     q_R(t)=\ell(F_t)/u_R,\qquad
     A(d)=L(\sigma_0\sigma_{d e_1}),\qquad
     T(L_*)=\operatorname{Cov}_0(\varepsilon,\tau_x\varepsilon).
$$
在固定实 $t>0$ 下，$q_R(t)\to Q_X(tv)>0$，且在零处的导数等于 $\int v$。严格正性也可由零处斜率、单调性得到。两份指数权合并后归一为 $F=e^{tW}/E e^{tW}$。由多盒式，在 $R$ 的磁单位与热单位下有
$$
      \ell(F)=2 u_R q_R(t)+O(u_R R^{-\eta}),\qquad
      L(F)=u_R^2 A(d) q_R(t)^2+O(1/p_R).                            \tag{3}
$$
这里 $\eta>0$ 可缩小。多盒式在 $R$ 的固定倍半宽下使用。$A(d)\asymp g_d^2/p_d$，由[热臂上幂](../../20261211-tangent-uniqueness/thermal/wedge.md)有 $p_R u_R^2 A(d)\gtrsim R^\eta$，故第二式的误差在主量级下为严格幂小量。两式亦在 $t=0$ 的某个固定小复圆盘内按绝对误差成立。确实，$U,W$ 的二阶矩一致有界且有 Wick 上盖，故分母在那里一致离零，$F_t$ 的一阶绝对矩有界。多盒展开对实虚部逐个使用，合并后除法按自带的非零分母执行。特别两式的误差可在零处取任意固定阶导数。

把合并后的读数看作中心 $x$、半宽 $O(d)$ 的单盒。远端磁公式及热秩一给
$$
 \begin{aligned}
       E_{tW}\sigma_0
            &=G(0,x)\left[\ell(F)
                            +O(g_d^{-1}(d/L_*)^\eta)\right],\\
       E_{tW}\varepsilon-E_0\varepsilon
            &=T(L_*)\left[L(F)
                            +O(p_d^{-1}(d/L_*)^\eta)\right].
 \end{aligned}                                                       \tag{4}
$$
第二式用 $T(L_*)\asymp p_{L_*}^2$ 与准乘性；输入仅为零场下热首项两端估计。两误差相对于 (3) 的自然尺度 $u_R$ 及 $u_R^2 A(d)$ 均比 $R$ 的任意固定负幂小，由 $L_*$ 的选择保证。这里的大端距离只为免逐一选取未给数值的幂指数，不要求改变格距列。

固定 $t>0$，沿所取列由 (3)–(4) 有
$$
        B_R(t;v)=\frac{T(L_*)}{2 G(0,x)}
                        u_R A(d)[q_R(t)+o(1)] .
$$
在原点取导时，直接在 (3)–(4) 的分子取二次项、分母取一次项。得到同一前因子乘 $\int v+o(1)$。两式取商，$t=1$ 即 (2)。实际上在统一小复圆盘上，$B_R(t;v)/B_R'(0;v)$ 的解析函数趋于 $Q_X(tv)/\int v$，因为原点处的可去因子除去后分母仍一致离零。

## 判据的范围

由 (2)，如果这些原格读数都有极限，则任意两枚方差一切线的正源 $Q$ 都相同，由 t13s 的[磁响应恢复](../../20261211-tangent-uniqueness/transport/charge.md)同律。最后由[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的紧性、矩传递与换单位链条得到 C。反向由归一磁切线唯一和 (2) 得到。

在 (1) 的比值里不再需要输入 $A(d),T(L_*)$ 或首项幂的数值。仍须在格源中指定场单位 $u_R$。该读数的终端位于源支撑外，不可把[平台公式 (5)](local.md)中两边共用的齐次强场误差直接代入。
