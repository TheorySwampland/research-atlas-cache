# 无穷远磁源的径向虚移与质量截断

采用 10 [无穷远源 (1)–(3)][source]、07 [无穷远源的物理图][pole]、[推进配对 (2)][boost]、本端[位置交换子 (1)](spread.md)及[标记函数演算 (2)–(4)](cutoff.md)与全部候选前提。下面按 10 的建议处理无穷远源。与单位首态不同，这里使用**径向**虚移，不需除以首谱或磁幅度，也无首谱上界的数值条件。

## 结论

任一实际切线 $Y$ 按 $K_Y(1)=1$ 取单位。$U=(A+Q)^{-1}\Lambda_\infty$ 的源规范为 $\Lambda_\infty(u_t^x)=1$，$p=|\mathbf P|$，$E$ 是 $A$ 的谱变量，$d\nu_U(E,p)$ 为 $U$ 的联合谱，未除以其范数。令 $1<p_*<3/2$ 为所用严格自由壁臂幂，
$$
                          \zeta=p_*/3>1/3 .
$$
对任意 $0<q<1$、$R\ge4$ 一致有
$$
 \boxed{\qquad
       \int_{p\le R} e^{2p}
         \left[\left(\frac{E-p}{R}\right)^q+\frac{E-p}{R}\right]
                         d\nu_U(E,p)\le C_q R^{-q\zeta}.
       \qquad}                                                       \tag{1}
$$
特别，10 [实磁源判据][green]的目标单位 $J_Y(R)=R^{-1/2}K_Y(1/\sqrt R)\le C R^{\beta-1/2}$，乘上 (1) 右侧后在 $q$ 足够接近一时趋零。$q$ 次项也可给 $M^2=E^2-p^2$ 的幂次集中，尚未迫使 $M=O(\sqrt R)$。

## 径向权

用 10 的 $U^+=\chi(p)U\in\operatorname{Dom}(A+Q)$，$\chi$ 在 $p\le1$ 为零、在 $p\ge2$ 为一。写 $D_0^+=(A+Q)U^+$，其谱支在 $1\le p\le2$，范数一致有界。$U$ 有一致 $A$ 算子图，但不能直接用 $U$ 作 $Q$ 型计算。令
$$
       t=1/R,\qquad \theta=1-t,\qquad Z=e^{\theta p}U^+ .
$$
有
$$
       Q[Z]+(1-\theta^2)\|DZ\|^2
           =\Re\langle Z,e^{\theta p}D_0^+\rangle\le C .             \tag{2}
$$
这是[水平指数矩 (1)](tube.md)的实相位证明，用截断径向权测试，右端只在紧频带读数。先在稍大 $\theta$ 取得共同有限上盖后再于当前 $\theta$ 去截断。$Q$ 型域取最大域。另由 10 的径向上盖、$E\ge p$，
$$
                \|Z\|^2\le C(1+\log R) .                           \tag{3}
$$
具体在 $p\ge3$ 上，$d\langle U,\mathbf1_p U\rangle/dp\le W(p)^2 m_Y(p)\le C e^{-2p}/p$，其中 $W=\sqrt{2/\pi}K_0$。

## 乘子和实部

置 $\epsilon=t^\zeta$，$H(x)=x_+^q\chi_0(x/\epsilon)$，其中 $\chi_0$ 为光滑非减截断，在 $x\le1$ 为零，在 $x\ge2$ 为一。取物理乘子
$$
      a(E,p)=e^{-tp}-e^{-tE},\qquad
      F=H(a(A,p)) Z .
$$
在标记空间上以 $T=e^{-tp}-S_t$ 代替 $a$，由交织 $D F=H(T)DZ$。谱在 $[-1,1]$，负谱已由 $H$ 截掉。由 (2) 的 $\|DZ\|\le C t^{-1/2}$、$\|y DZ\|\le C$，在[实幂稿 (4)](cutoff.md#标记空间的有界差)的证明中直接取 $\delta=2p_*/3$ 即有
$$
       \|[y,H(T)]DZ\|\le C_q\epsilon^q,\qquad
       \Re Q(F,Z)\ge -C_q\epsilon^q .                              \tag{4}
$$
主项为 $\langle H(T)yDZ,yDZ\rangle\ge0$。这同时给 $F$ 的位置型域，无需 $K\ge p$。

以 $e^{\theta p}F$ 的水平紧带截断测源方程，取实部，有
$$
 \begin{aligned}
 \Re\langle F,e^{\theta p}D_0^+\rangle
  ={}&\Re Q(F,Z)
        +(1-\theta^2)\int E H(a)\,d\nu_Z \\
    &+\theta\int t(E e^{-tp}-p e^{-tE})H'(a)\,d\nu_Z .             \tag{5}
 \end{aligned}
$$
左边绝对值至多 $C t^q$，因为在源频带 $H(a)\le(tE)^q$，$U$ 有 $A$ 算子图。

核对径向交叉项。令 $n_i=P_i/p$，只在 $p\ge1$ 使用，原点附近任意光滑延伸。两槽的水平 Fourier 梯度分别加上和减去 $\theta n$ 乘梯度场本身。交叉项除以 $\theta$ 为
$$
   \Re\sum_i\big[
        \langle n_i\widehat{D F},\partial_i\widehat{D Z}\rangle
              -\langle\partial_i\widehat{D F},n_i\widehat{D Z}\rangle
            \big].
$$
由 $D^*\partial_i D=iJ_i$ 的动量表象，这就是
$\Re\sum_i\langle H(a)Z,(n_i iJ_i+iJ_i n_i)Z\rangle$。反自伴性取半个交换子，$n_i$ 与 $H(a)$ 对易，故乘子为
$$
          -\sum_i n_i(E\partial_{P_i}+P_i\partial_E)H(a)
                   = t(E e^{-tp}-p e^{-tE})H'(a) .
$$
$n_i$ 本身的导数不留余项。所有算子计算可先将两端的 $Z$ 乘相同光滑水平紧带截断，在原方程测试处使用相应平方。等价地先在虚移后的型式中测试 $\chi_N^2 F$，将一份 $\chi_N$ 搬到 $Z$ 槽，微分截断的误差用两份 $A,Q$ 型界趋零。在固定紧带上 $Z$ 由有 $A,J_i$ 图的 $U$ 作平滑水平乘子得到，$H(a)$ 的真实推进差商对固定 $t$ 由 $C_t E$ 支配，可在该域求导。两份截断同作后交换子已是纯乘子，撤去时对固定 $t$ 由 $C_t E$ 和 (2) 支配。没有假设 $e^{2\theta p}U^+$ 是二次向量。

## 低频与高频一起估

对 $z=t(E-p)$ 有
$$
    t(E e^{-tp}-p e^{-tE})/a=tE+z/(e^z-1)\ge 1+tp .
$$
又 $a H'(a)\ge q H(a)$。故 (4)–(5) 给
$$
          \int (1+tE)H(a)\,d\nu_Z\le C_q\epsilon^q .                \tag{6}
$$
先只看 $R/2\le p\le R$，$R\ge6$。有 $a\asymp \min(z,1)$ 且 $e^{2\theta p}\asymp e^{2p}$。若 $a\ge2\epsilon$，(6) 已控制 $z^q+z$。在 $a<2\epsilon$ 上，对充分大 $R$ 有 $z\le C\epsilon$，而这一整档的 $\nu_Z$ 质量至多 $C$，由 (3) 证明中的 $dp/p$ 上盖。故该档至多 $C_q R^{-q\zeta}$。

对其余半径，依次使用参数 $T=2^{-j}R$ 的同一结论，在 $T/2\le p\le T$ 重新选择径向虚移和热核。换回 (1) 的分母 $R$ 后费用至多
$$
           C_q\sum_{6\le T\le R,\ T=2^{-j}R}
                    (T/R)^q T^{-q\zeta}\le C'_q R^{-q\zeta}.
$$
这样避免了在低动量处直接用 (3) 的对数损失。剩余固定紧带直接用 $U$ 的 $A$ 图，费用 $O(R^{-q})$，即得 (1)。

[source]: ../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[pole]: ../../20261211-ising-c4-07-radial-comparison/exterior/pole.md
[boost]: ../../20261211-tangent-uniqueness/shell/ground/boost.md
[green]: ../../20261211-ising-c4-10-replica-coupling/orbit/green.md
