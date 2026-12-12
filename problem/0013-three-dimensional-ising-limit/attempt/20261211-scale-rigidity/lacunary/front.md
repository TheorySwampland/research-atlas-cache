# 无穷远磁源在动量波前上的等距式

采用 07 [无穷远磁点 (1)–(4)][infty]、[物理图 (1)–(8)][pole]、[全半径预解 (1)–(4)][orbit]、10 [高频源 (1)–(3)][source]及本支[混合通量 (3)、(6)](phase.md)的方法。仍保留这些页面的候选前提。取任意固定实际切线 $X$ 的同一无穷远磁源 $\Lambda_\infty$。写
$$
 \begin{aligned}
      U_r&=(Q+r^2A)^{-1}\Lambda_\infty,\qquad
              F_r=\widehat{D U_r},\\
      G(r)&=\|F_r\|^2,\qquad H(r)=\int_0^r 2s G(s)\,ds .
 \end{aligned}
$$
这里 $G(r)\asymp 1/(r^3K_X(r))$，$H(r)\asymp 1/(r K_X(r))$，尤有 $H(0+)=0$。$U_r$ 一般不在 $Q$ 型域里，**两份预解的差**在二次位置算子域内。$p=|\mathbf P_X|$ 为真面动量模，径向测度为 $p\,dp$，圆周平均并入内槽。$\nabla$ 在固定标架中为二维动量梯度。

## 出射部分和精确平方

在 $p>0$ 上令
$$
     W(q)=\sqrt{2/\pi}\,K_0(q),\qquad
     \Phi_r(p)=F_r(p)/W(rp),\qquad
     Z_r(\mathbf p)=e^{rp} F_r(\mathbf p).
$$
$K_0$ 是第二类修正 Bessel 函数。则
$$
          M_{rt}=\lim_{p\to\infty}
                       \langle \Phi_r(p),\Phi_t(p)\rangle
                                                                    \tag{1}
$$
存在且为半正定核。若 $m$ 取 10 [实磁源稿][green]的源密度，则
$$
        M_{rr}=\frac{1}{rK_X(r)}m_{X_{[r]}}(\infty).
$$
确实 07 [全半径换元][orbit]给 $U_r^X$ 在 $X_{[r]}$ 单位为 $U_1^{X_{[r]}}/(r g_X(r))$，再按[混合径向谱 (1)](phase.md)换元即可。

取 Hilbert 空间中的 $a_r$ 使 $\langle a_r,a_t\rangle=M_{rt}$。有相同空间中额外变量 $v>0$ 的向量 $\sqrt{2r}e^{-rv}a_r$，其 $dv$ 平方范数为 $M_{rr}$。对任意有限个正半径 $r_i$ 与复数 $c_i$ 满足 $\sum c_i=0$，
$$
 \boxed{\begin{aligned}
    &\int_0^\infty p\left\|\nabla\sum_i c_i Z_{r_i}(p)\right\|^2dp
       +\int_0^\infty\left\|\sum_i c_i\sqrt{2r_i}e^{-r_i v}a_{r_i}
                               \right\|^2dv\\
      &\hspace{8mm}=-\frac12\sum_{i,j}\bar c_i c_j
                \frac{r_i-r_j}{r_i+r_j}\big[H(r_i)-H(r_j)\big].
 \end{aligned}}                                                     \tag{2}
$$
第二项表示波前外极限所留的能量，仍可能为零。所有半径共享同一源，右侧只读 07 的 $H$。特别取 $c=(1,-1)$，右侧为 $(r-t)(H(r)-H(t))/(r+t)$。由此有极限
$$
        \mathcal G_r=\lim_{t\downarrow0}\nabla(Z_r-Z_t)
                        \quad\text{于动量二次空间}.
$$
因为 $M_{tt}\to0$，将 (2) 取实、复极化并送共同基点到零，得
$$
  \boxed{\qquad
        \langle\mathcal G_r,\mathcal G_t\rangle+
                \frac{2\sqrt{rt}}{r+t}M_{rt}
                   =\frac{t H(r)+r H(t)}{r+t} .
       \qquad}                                                      \tag{3}
$$
这里 $\mathcal G_r$ 已扣掉低频公共项，不能直接当成 $\nabla Z_r$。

## 只用正半径环带

在水平动量 $p>0$ 的任意紧环上，$F_r$ 都有一阶 Sobolev 代表。若用 $F_t$ 乘任意光滑紧支于该环的实径向函数 $\eta$ 测 $U_r$ 的方程，得
$$
    \int p \left[
       \eta'\langle F_t,F_r'\rangle+
       \eta\big(\langle\nabla F_t,\nabla F_r\rangle+
                            r^2\langle F_t,F_r\rangle\big)\right]dp=0.
                                                                    \tag{4}
$$
确实 10 [高频源 (1)][source]的低端截断半径可取成任意固定正数。该论证只用 07 的预解差对 Schwartz 平移积分，源位于被截去的低环。对每个固定 $r$ 可先换元到半径一，取低端截断使右侧的支撑与测试不交。由任意有界 Lipschitz 水平乘子保持最大位置型域得到 (4)。在任何 $p\ge P>0$ 上 $F_r,\nabla F_r$ 均二次可积。

同槽应用 10 [高频源 (2)][source]的计算，$\|\Phi_r(p)\|^2$ 在尾部非增，且 $\int_{p_0}^\infty \|\nabla\Phi_r(p)\|^2 dp<\infty$。也可在(4)两槽换成同一 $U_r$，消去 $W$ 方程的零阶项后直接积分。对异槽，按[混合通量 (3)、(6)](phase.md)取谱参数零，使用 $W(rp)$ 作尾解。因而
$$
    \langle\Phi_t(p),\Phi_r'(p)\rangle
      =-\int_p^\infty
          \frac{q W(rq)^2}{p W(rp)^2}
                      \langle\nabla\Phi_t(q),\nabla\Phi_r(q)\rangle\,dq .
                                                                    \tag{5}
$$
确实 (4) 允许乘 $W(rp)/W(tp)$ 后在内紧段测试。积分常数为零，因先沿一列两份向量有界且导数有界的点去无穷远。由 $W(p)\sim e^{-p}p^{-1/2}$，核在尾部有 $C_r e^{-2r(q-p)}$ 上盖。故 (5) 在 $dp$ 一次可积并趋零，从而得 (1)。这里未将[复半径证明](phase.md)中 $\Re\lambda>0$ 的步骤用于此源。

## 有限波前

对 $P>0$，定义
$$
 \begin{aligned}
       E_{rt}(P)&=e^{(r+t)P}
         \int_P^\infty p\big[\langle\nabla F_r,\nabla F_t\rangle
                          +rt\langle F_r,F_t\rangle\big]dp .
 \end{aligned}
$$
每个 $P$ 给半正定核，且
$$
 \boxed{\begin{aligned}
       E_{rt}(P)
           &=-P e^{(r+t)P}
             \frac{r\langle F_r,F_t'\rangle+
                               t\langle F_r',F_t\rangle}{r+t}(P),\\
       -E_{rt}'(P)
           &=P\langle\nabla Z_r(P),\nabla Z_t(P)\rangle,\\
       \lim_{P\to\infty} E_{rt}(P)
           &=\frac{2\sqrt{rt}}{r+t}M_{rt}.
 \end{aligned}}                                                     \tag{6}
$$
首行在 (4) 两种次序上分别从 $P$ 积至无穷远，再以 $r,t$ 加权，正得 $rt$。无穷端无额外常数，因为 $p\langle F_r,F_t'\rangle$ 在尾部绝对可积且其分布导数亦绝对可积。微分定义并代入首行，即得次行。最后用 (5)、$W(rP)\sim e^{-rP}/\sqrt{rP}$ 和 $\partial_P\log W(rP)\to-r$ 即得末行。故对每个 $P>0$ 已有
$$
       E_{rt}(P)=\frac{2\sqrt{rt}}{r+t}M_{rt}+
                      \int_P^\infty p
                        \langle\nabla Z_r,\nabla Z_t\rangle\,dp .
$$

## 低频边界及相消

对每个固定 $r>0$，
$$
             P^2\int_P^\infty p\|\nabla F_r\|^2dp\longrightarrow0
                                    \qquad(P\downarrow0).           \tag{7}
$$
在 (4) 同槽用 $\eta=\chi^2$，$\chi$ 在 $P$ 以上为一，在 $P/2$ 以下为零，导数 $O(1/P)$。先加大半径截断再撤去，展开并吸收半份梯度平方，(7) 的左侧至多为 $C\int_{P/2}^P p\|F_r\|^2dp\to0$。因而在 $E(P)$ 对 $c$ 的二次式中，每个 $e^{r_iP}$ 都可在**向量**上换为一，误差在二次范数中趋零。用 $\sum c_i=0$ 后 $\sum c_i U_{r_i}$ 属于 $Q$ 型域，得到
$$
      \lim_{P\downarrow0} c^*E(P)c
          = Q\Big[\sum c_i U_{r_i}\Big]
                         +\Big\|\sum c_i r_i D U_{r_i}\Big\|^2 .
$$
由 07 [全半径预解 (1)、(3)][orbit]，
$$
       Q\sum c_i U_{r_i}= -\sum c_i r_i^2 A U_{r_i},\qquad
       \langle F_r,F_t\rangle_{L^2}=\frac{H(t)-H(r)}{t^2-r^2} .
$$
第二式在对角用连续值。两项相加并对称化，系数为 $-(r_i-r_j)^2/2$。这给 (2)。对 $t\downarrow0$ 的外极限，(1) 中的 $m(\infty)$ 一致有界，$1/(tK_X(t))\to0$，故 (3) 中的取限有效。[波动方程](wave.md)说明 $P$ 这个界面也可以作为真实波前读取。尚未从等距式控制 [10 的实磁源上盖][green]。

[infty]: ../../20261211-ising-c4-07-radial-comparison/exterior/infinity.md
[pole]: ../../20261211-ising-c4-07-radial-comparison/exterior/pole.md
[orbit]: ../../20261211-ising-c4-07-radial-comparison/exterior/orbit.md
[source]: ../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[green]: ../../20261211-ising-c4-10-replica-coupling/orbit/green.md
