# 窄纵条的原子上盖允许缓变的动量相位

采用 t16x [固定倍纵条 (1)–(8)](../../../20261211-ising-kac-fold/path/strip.md)、[两位置 (1)、(4)](../../../20261211-ising-kac-fold/mirror/boost.md)、[能带 (1)–(2)](../../../20261211-ising-kac-fold/mirror/weight.md)、05 [固定位置强极限 (1)](../../../20261211-ising-c4-05/boost/strong.md)、[变宽窗 (1)](../../../20261211-ising-c4-05/action/vary.md)及各自列出的候选前提。每条实际磁切线固定。$\tau=\sqrt2\epsilon=1/R$，$A$ 为真面能量，$B_\epsilon$ 为[离窗推进稿](packet.md)的实推进。记
$$
   E_\epsilon=\tau B_\epsilon A B_\epsilon^*=b+\epsilon^2 a,\qquad
   d_\epsilon=b-\epsilon^2 a,\qquad
   I=\nabla A^{-1/2},\quad J_\epsilon=I B_\epsilon^* .
$$
真空上 $I=0$。外部纵向动量 $n$ 的正号取为推进后 $n/R=d_\epsilon$。

## 相位及结论

任取一族模一的 Borel 函数 $v_\epsilon$ 于实轴，满足每个 $l\in\mathbb R$ 下
$$
         \sup_u |v_\epsilon(u+\tau l)-v_\epsilon(u)|\ \longrightarrow0 .
                                                                    \tag{1}
$$
写 $V_\epsilon=v_\epsilon(d_\epsilon)$。允许在不同的参数列上另选相位。则对每个固定向量 $\psi$、固定 $L<\infty$、有界非负连续横窗 $g$，
$$
 \boxed{\quad
    \limsup_{\epsilon\downarrow0}\sup_r\
      \|\sqrt{g(y)}\,\mathbf1_{\{|x-r|\le L\tau\}}
                                      J_\epsilon V_\epsilon\psi\|^2
        \le\left\langle\psi,
                     \int g(y)\lambda_{\rm at}(dy)\,\psi\right\rangle .
 \quad}                                                            \tag{2}
$$
$\lambda$ 是光面含横质心的共同谱上的位置概率，$\lambda_{\rm at}$ 取每份概率的全部位置原子。真空上右边取零。采用 02 [完整物理空间无原子](../../../20261211-ising-c4-02-entropy/infinite/atom.md)及其有待复核的上游时，(2) 右边恒为零。尤其不用给固定带的输入限制角动量或质量。对 $\psi\in\operatorname{Dom}\sqrt A$，还可将 $J_\epsilon V_\epsilon\psi$ 改成
$\sqrt\tau\nabla B_\epsilon^*V_\epsilon\psi$，在右边相应将 $\psi$ 换成 $\sqrt b\,\psi$。这是因 $V_\epsilon$ 与 $E_\epsilon$ 交换，$\sqrt{E_\epsilon}\psi\to\sqrt b\,\psi$。

## 两份位置型的共轭

对固定实光滑紧支面权 $f(x,y)=\chi(x)g(y)$，$Q_f=I^* f I$，$L_f=\nabla^* f\nabla$，有
$$
 \boxed{\begin{aligned}
    V_\epsilon^*B_\epsilon Q_f B_\epsilon^* V_\epsilon
                       &\to\chi(0)G_g &&\text{强收敛},\\
    T_f'=\tau V_\epsilon^*B_\epsilon L_f B_\epsilon^* V_\epsilon
                       &\to\chi(0) H_g &&\text{对固定紧能带输入强收敛}.
 \end{aligned}}                                                    \tag{3}
$$
$G_g=\int g\,d\lambda,\ H_g=bG_g$。第一行 $\chi=1$ 时也成立。事实上在梯度的位置截面各自按平移送回标记原点后，$J_\epsilon V_\epsilon$ 正是对 $J_\epsilon$ 的纵动量乘 $v_\epsilon(n/R)$。这是平移的交织，亦见 t16x 纵条稿 (3)。在标记空间与 $f$ 的交换差算子范数至多
$$
       \|g\|_\infty\int |\widehat\chi(l)|\,
                    \sup_u|v_\epsilon(u+\tau l)-v_\epsilon(u)|\,\frac{dl}{2\pi},
$$
趋于零，$\chi=1$ 时为零。由 05 固定位置强极限得第一行。注意这里没有直接把 $V_\epsilon$ 与 $G_g$ 交换。

第二行按 t16x 两位置稿 (1) 的截法。先在输出 $E_\epsilon$ 上截到充分大固定带，用 $E_\epsilon^{1/2}$ 放在第一行两侧，左侧含截断，右侧输入在固定 $A$ 能带。右边 $\sqrt b$ 与 $G_g$ 交换。去截断用能带稿 (1) 第二行，因 $V_\epsilon$ 与 $A,E_\epsilon$ 都交换，换回真面后仍在 $A\le C/\tau$ 带，截在 $E_\epsilon>3C$ 后范数为 $O_{f,C}(\tau^\delta)$。得到 (3)。

## 新纵条仍与外部光荷交换

下面列出 t16x 纵条稿更改处。对给定中心列 $r_\epsilon$，用
$$
    Q_\epsilon'(F)=(J_\epsilon V_\epsilon)^*
                         F((x-r_\epsilon)/\tau,y)(J_\epsilon V_\epsilon)
$$
取 $C_c$ 测试的弱算子子列极限 $Q'(F)$。全测度至多一。由 (3) 首行，有 $Q'(\mathbb R,dy)\le\lambda(dy)$，且若中心离零有正距，极限为零。只须处理 $r_\epsilon\to0$。$V_\epsilon$ 与 $d_\epsilon$ 交换，故 $Q'$ 对纵向平移协变，生成元仍为 $b$。

取实光滑紧支 $F$，令 $p_\epsilon=F((x-r_\epsilon)/\tau,y)$。若 $g$ 的支撑与 $F$ 的横投影隔正距，取 $\chi(0)=1$ 的固定 $f$。定义 $T_p'$ 同 (3) 次行，权换成 $p_\epsilon$。对固定物理紧能带输入有统一范数上盖，因为输入乘 $V_\epsilon$ 后在同一物理带，$p_\epsilon$ 的 Lipschitz 常数至多 $C_F/\tau$，故 05 变宽窗稿的估计不变。它在任意两个固定紧能带输入间的弱极限仍为
$\sqrt b\,Q'(F)\sqrt b$ 的配对，由 $E_\epsilon^{1/2}$ 作用于固定输入得到。对两枚紧能带输入 $\phi,\psi$，有
$$
       \langle T_p'\phi,T_f'\psi\rangle
                -\langle T_f'\phi,T_p'\psi\rangle\longrightarrow0 .
$$
这是 t16x 纵条稿 (5)，在两个输入上先乘 $V_\epsilon$。该式误差 $O(\tau^{1-\rho})$ 在所用能带的单位球上成立，主项是两位置导数的 Hermitian 型。由 (3) 第二行，用一弱一强取限，仍得 $[Q'(F),H_g]=0$ 按谱投影交换。

此后三项输入和 t16x 纵条稿 (2)–(4) 相同，直接采用其 (6)–(8) 的带标记扩张。具体地，在取样位置 $y$ 的直积分上，纵条作用与外部能量 $b(1-\lambda(\{y\}))$ 交换，故平移协变只剩 $b\lambda(\{y\})$。在 $\lambda(\{y\})=0$ 处只能得到有限平移不变测度，必为零。压回得 (2) 的上盖。横向无穷远由 (3) 首行取 $\chi=1$ 后的横位置紧性去掉。

**范围。** (1) 允许在任意正紧动量带上使用 $e^{il_\epsilon\log b}$ 的函数形状，其中 $|l_\epsilon|=o(R)$，自变量取 $b=d_\epsilon$ 并在该紧带外作缓变延拓。也允许其他相位。不对相位加一阶导数假设。
