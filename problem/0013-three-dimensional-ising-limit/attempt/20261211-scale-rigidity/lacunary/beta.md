# 一次 Beta 平均变成正的长度热窗

采用[单半径取等 (1)–(6)](bessel.md)和[零频截断 (1)–(5)](ims.md)的候选输入。令 $0<\delta<1/4$。取两个概率分布
$$
             U\sim\mathrm{Beta}(1/2-\delta,1/2-\delta),\qquad
             V\sim\mathrm{Gamma}(1-\delta,1),
$$
Gamma 的速率为一。沿用 $Wg=g(\Lambda)C$，$\kappa>0$，$V_t=I[t^2/(t^2+m^2)]$，$n_X(t)=\langle I1,V_t\rangle$。记
$$
        H_C(q)=\|e^{-q\Lambda^2/2} C\|^2=\int e^{-qS^2}\,d\nu(S).
$$

## 一份平方及其取等

对 $t>0$ 有
$$
 \boxed{\begin{aligned}
   \mathbb E_V H_C(t^2/V)-\kappa^2\mathbb E_U\frac1{n_X(t/\sqrt U)}
         &=\mathbb E_U
           \frac{\|Wf_{t/\sqrt U}-
                       \kappa V_{t/\sqrt U}/n_X(t/\sqrt U)\|_{t/\sqrt U}^2}
                {(t/\sqrt U)^2}\ \ge\ 0 .
 \end{aligned}}                                                     \tag{1}
$$
$f_t$ 为[单半径稿](bessel.md)的实试探，$\|z\|_t^2=\|Mz\|^2+t^2\|z\|^2$。左侧只取真实内部长度热窗与磁谱的实预解值。若在**一个** $t,\delta$ 取等，则由正概率平均，至少一个参数取[单半径稿 (1)](bessel.md)的等号，因此 $X$ 在维数 $1/2+\delta$ 有整场尺度律。这里的 $H_C$ 用长度平方，区别于[动量波前](front.md)的 $H$。

## 标量恒等式

对每个 $S\ge0$，
$$
    \boxed{\qquad
       \mathbb E_U\left[
          f_{t/\sqrt U}(S)^2+
              \frac{U}{t^2} f_{t/\sqrt U}'(S)^2\right]
                       = f_{2t}(S)
                       =\mathbb E_V e^{-t^2 S^2/V}.
          \qquad}                                                   \tag{2}
$$
这也说明直接将 $f_t^2+t^{-2}f_t'^2$ 当作对 $S^2$ 完全单调并不必要。取 $z=t^2 S^2$，$F(z)=f_1(\sqrt z)$，$J(z)=F(z)^2$，由长度方程 $4zF''+4\delta F'=F$，
$$
          f_1(\sqrt z)^2+ f_1'(\sqrt z)^2
                              =2(zJ''(z)+\delta J'(z)).
$$
另令 $U_0\sim\mathrm{Beta}(3/2-\delta,1/2-\delta)$。其律乘 $1/(2U_0)$ 恰为 $U$ 的概率律。现在有
$$
                     \mathbb E_{U_0} J(z/U_0)=F(4z).
                                                                    \tag{3}
$$
确实独立取 $V_1,V_2$ 与 $V$ 同律，并独立于 $U_0$。$T=V_1+V_2$ 和 $B=V_1/T$ 独立，分别为形状 $2-2\delta$ 的单位速率 Gamma 及两个参数均为 $1-\delta$ 的 Beta。变量 $A=4B(1-B)$ 服从 $\mathrm{Beta}(1-\delta,1/2)$。故 $A U_0$ 服从 $\mathrm{Beta}(1-\delta,1-\delta)$，乘 $T$ 得到和 $V$ 相同的律。这两步可由 Beta 积分取整数矩、或独立 Gamma 比值的密度换元得到。于是
$$
            \frac1{4U_0}\left(\frac1{V_1}+\frac1{V_2}\right)
                        =\frac1{A U_0 T}
$$
与 $1/V$ 同律，证 (3)。在 $z>0$ 对 (3) 作用 $z\partial_z^2+\delta\partial_z$，左边即 (2) 的第一项，右边是 $F(4z)$。可按 Laplace 表示在正紧段上求导。$S=0$ 直接代入。将 (2) 对 $d\nu$ 积分，用[最小能量 (5)](ims.md)即得 (1)，各正项可按 Tonelli 交换，$H_C$ 在零端至多多项式增长。

## 直接在高频预解壳上测试

再使用主端[全内部初值](../sphere/rest.md)、[双楔初值](../sphere/initial.md)和 10 [源壳弱下盖 (4)][green]的全部假设。设 $X$ 固定，$r=\sqrt R\to\infty$，$Y=X_{[r]}$，采用 10 [动量入口 (1)][inlet]的历史上盖。令 $m_Y$ 取该端的**无穷远源**密度，$J_Y(R)=K_Y(1/\sqrt R)/\sqrt R$。对 $x>0$ 写
$$
          R_Y(x;R)=\frac{J_Y(R)}{2\pi}\,
                              \mathbf1_{Rx\ge3}\,m_Y(Rx).
$$
则
$$
 \boxed{\qquad
      \liminf_{R\to\infty} 4 J_Y(R)\,
          \mathbb E_V\big[\mathbf1_{Rt^2/V\ge3}\,m_Y(Rt^2/V)\big]
           \ge \mathbb E_U\frac1{n_X(t/\sqrt U)} .
      \qquad}                                                       \tag{4}
$$
极限沿上述列。若在一个 $t,\delta$ 取等，仍给单切线整场尺度律。确实先在实现下极限的子列上取一个推进弱极限及其源 $C$，有 $H_C(x)\le\liminf R_Y(x;R)$ 于每个固定 $x>0$，见 10 源壳稿 (4)。代入 (1)，以 $\kappa^2=1/(8\pi)$ 和 Fatou 得 (4)。取等则 (1) 取等。未证明 (4) 的反向，也没有因 $V$ 是概率分布而去掉所引历史条件。

[green]: ../../20261211-ising-c4-10-replica-coupling/orbit/green.md
[inlet]: ../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md
