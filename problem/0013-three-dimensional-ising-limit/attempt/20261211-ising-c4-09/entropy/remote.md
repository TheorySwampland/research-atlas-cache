# 远探针的梯度误差同时保留磁荷与内标

Lacia，ising-09。采用[小区振幅 (1)–(3)](../../20261211-ising-kac-fold/amplitude.md)、[有间隙的相对传递 (1)、(3)](../cosine/relative.md)、[偶图样融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)、[有号图样 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)及[共同实场差比较](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)的候选输入。以下不要求内场弱、分盒总荷缓增或 $b$ 有正下盖。新增的是内标偶投影的**一次范数**上盖。

## 结论

题定无限体积临界自由原格，$h\ge0$ 支在 $B_r(o)$，$r\ge1$。写 $Q=Q(h)$ 为远端磁荷，$b_x=\partial_{h_x}Q(h)$，$G_y=G(o,y)$，$q_s=G(0,\lfloor s\rfloor e_1)$，$g_s=\sqrt{q_s}$。取 $x\in B_r(o)$，$y,z$ 距 $o$ 的最小距离为 $L\gg r$，允许 $y=z$。存在模型指数 $\gamma>0$ 使
$$
 \begin{split}
    0\le \partial_{h_x} E_h[\sigma_y\sigma_z]
        &\le C (r/L)^\gamma b_x Q\,G_yG_z,\\
    -\kappa_{3,h}(x,y,z)&=2 b_x Q\,G_yG_z(1+O((r/L)^\gamma)).       \tag{1}
 \end{split}
$$
特别地，对 $|y-o|=L\gg r$，
$$
 \boxed{\qquad
              -\partial_{h_y} b_x
                   =2 G_y Q\, b_x(1+O((r/L)^\gamma)).
 \qquad}                                                            \tag{2}
$$
先对有限剂量写出。若含硬钉，可先对其余站取硬钉，$x$ 本站若也钉死，可先将两边同除 $1-\tanh^2 h_x$，取 $\partial_{p_x}$ 版，$p_x=\tanh h_x$。固定有限表的分式连续，这个版本同样有效。即使 $Q g_r$ 和 $b_x$ 都任意小，误差仍相对这两者的乘积给出。

## 偶投影

取足够大固定 $M$，在 $\partial B_{Mr}(o)$ 的自旋记录上作零场条件期望 $\pi$。写 $W_h=e^{\sigma(h)}/E e^{\sigma(h)}$，$m_x=E_h\sigma_x$，
$$
    F_x=W_h(\sigma_x-m_x),\qquad
    F_x^{\rm ev}(\sigma)=\tfrac12(F_x(\sigma)+F_x(-\sigma)).
$$
则
$$
              \boxed{\quad \|\pi F_x^{\rm ev}\|_1\le C q_r Q b_x .\quad}
                                                                    \tag{3}
$$
在原格加一枚自由鬼点 $a$，以键 $h_i$ 接支撑站。记增广零场律为 $P_*$。给定记录 $v$，写
$$
   d(v)=P_*(v)/P_0(v),\qquad p(v)=E_*[\sigma_a\mid v],\qquad
   m_\pm(v)=E_*[\sigma_x\mid \sigma_a=\pm1,v].
$$
给定鬼点的两份律正是 $\pm h$，故
$$
     \pi F_x^{\rm ev}(v)
        =d(v)\left(\frac{m_+(v)-m_-(v)}2-m_x
                         +p(v)\frac{m_+(v)+m_-(v)}2\right).
                                                                    \tag{4}
$$
首个差在减去 $m_x$ 后非正。确实在给定外壁的内部图上，两个场为同一有号壁场加 $\pm h$。由 Ding–Song–Sun 的实场差比较，磁化之差不超过去掉共同壁场后的差，也就是内部自由图 $h$ 场均值的二倍。由 GKS 恢复全格键得上盖 $2m_x$。

另一方面，由 FKG 和[接线估计 (2)](../../20261211-ising-kac-fold/amplitude.md)，
$$
                 |p(v)|\le C g_r Q,\qquad |p(v)|\le1/4 .
$$
把壁全钉正即同一枚鬼点与接线壁的二点。按[相对投影 (3)](../cosine/relative.md)，对 $\pm h$ 有
$$
                 d(v)(1\pm p(v))\,|m_\pm(v)\mp m_x|
                            \le C g_r b_x .
$$
这里 $b_x(-h)=b_x(h)$。所以 (4) 的正部逐图样至多 $C q_r Q b_x$。由于 $E F_x^{\rm ev}=0$，一次范数为正部期望的二倍，得到 (3)。无需先为负部给逐图样界。

## 两枚外标

下面只在零场下计算。$\partial_{h_x}E_h[\sigma_y\sigma_z]=E[F_x^{\rm ev}\sigma_y\sigma_z]$，下盖由 GKS。把 (3) 的内投影再传至半径 $L/4$ 的界面，得偶函数 $U$。由均值零和[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)，分解正负部可得
$$
                    \|U\|_\infty\le C (r/L)^\gamma q_L Q b_x.      \tag{5}
$$
所需偶融合因子为 $C(r/L)^\gamma q_L/q_r$，因为原投影读数只在 $Mr$ 的盒中。设 $|y-o|=L\le |z-o|=D$。

* 当 $D\le C_0 L$，若 $|y-z|\ge c_0 L$，将 $\sigma_y,\sigma_z$ 分别投到半径 $c_0 L/4$ 的不接触界面，各预测由正臂上盖为 $C g_L$。因 $G_y G_z\asymp q_L^2$，乘 (5) 即得第一式。若两站接近，在以 $y$ 为心的小固定比例 $L$ 的盒内，将 $\sigma_y\sigma_z-G(y,z)$ 投到该盒界面。由偶融合用于半径 $1\vee|y-z|$ 的内组，需先把两枚站各投到半径为其间距固定小倍的界面，使内读数一次范数至多 $Cq_{1\vee|y-z|}$。因此大盒上的中心化投影至多 $C q_L$。两站相同时中心化项为零。由于 $EU=0$，仍得所需上盖。
* 当 $D>C_0 L$，$C_0$ 取充分大，将 $\sigma_y$ 投到半径 $L/4$ 的界面得 $M_y$，$|M_y|\le C g_L$。内读数 $U M_y$ 支在 $B_{2L}(o)$。将 $\sigma_z$ 投到半径 $D/4$ 的界面得 $M_z$，$|M_z|\le Cg_D$。由[有号投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)及磁荷一次范数上盖，
  $$
       |E[U M_y M_z]|\le C(g_D/g_L)\|U\|_\infty g_L g_D .
  $$
  结合 (5) 与 $G_yG_z\asymp q_L q_D$ 即得。

所有界面投影均隔开相乘的其它记录，故可由最近邻条件独立逐次作出。$c_0$ 取充分小保证近对使用融合，整数取整时有界距离可直接用常数。再由相对传递，
$$
        \Gamma_h(x,y)=b_x G_y(1+O((r/L)^\gamma)),\qquad
        m_h(y)=Q G_y(1+O((r/L)^\gamma)).
$$
后式由[实际振幅稿 (3) 后](../../20261211-ising-kac-fold/amplitude.md)的奇投影。把两式和对 $z$ 的对应式代入
$$
   \partial_{h_x} E_h[\sigma_y\sigma_z]
       =\kappa_{3,h}(x,y,z)+\Gamma_h(x,y)m_h(z)+\Gamma_h(x,z)m_h(y)
$$
得到 (1)。将 $z$ 送远即得 (2)。

## 切线与一份有序增量

对任意实际切线 $X$ 的固定正常数倍、非负有界紧支体密度 $h$ 和正距分离位置，(1)–(2) 按[点标传递](limit.md#原格逼近)成立，$G_y$ 换为 $K_X(o,y)$。在 (1) 取 $y,z$ 互异或按两枚分离体窗积分，未把连续点场的平方当函数。原格 $b_x$ 无单位因子，$Q$ 除格胞单位，$G$ 乘其平方，三阶累积量乘其立方。对固定盒 $B_r(o)$ 内 $0\le h\le h'$，$f$ 为盒外距 $o$ 至少 $L\gg r$ 的非负紧支体窗，则
$$
  \boxed{\quad
  b_h[f]-b_{h'}[f]
     =K_X(o,f)\left[Q(h')^2-Q(h)^2\right]\,(1+O((r/L)^\gamma)).
  \quad}                                                            \tag{6}
$$
这里 $K_X(o,f)=\int K_X(o,y)f(y)\,dy$。沿 $h+s(h'-h)$ 积分 (2) 即得，$DQ(h)[h'-h]$ 非负。估计可延拓到两份有序的正硬钉图样，按共同剂量增至无穷。直接相减两份[单组振幅 (1)](../../20261211-ising-kac-fold/amplitude.md)只能对各自的磁荷平方计误差，(6) 则允许两份平方差任意小。
