# 真长度试腿在磁点上不能落到非真空的零纵动量

Lacia。采用[径向试腿 (1)](radial.md)、[单磁谱界 (1)][scalar]、[点型 (1)–(3)][point]、08 [抛物线截断 (4)–(5)][tight]、07 [沿直线不变的向量 (1)][ground]、[真空放大][vacuum]、[局部正规表示 (1)][local]及[点型在能带上的传递][pass]和各自的候选前提。模型、磁权及无穷多阶首项恒一的假设同径向试腿。这里不要求慢纵站先落在原点。与[局域荷](local.md)合用时，可检验其中纵动量为零的旁观波。

## 结论

在能量紧超积 $\mathcal L$ 写 $a,b,k$ 为光向标架中的三个物理平移生成元，$M^2=2ab-k^2$。记 $\mathcal V_{\rm vac}$ 为原列逐条真空投影的超积的像，带磁权直积分时包括所有中心系数。写
$$
      \mathcal V_{\rm soft}=\ker b\ominus\mathcal V_{\rm vac},\qquad
        Q_i=b_i(Y_i^2+\Lambda_i^2),\qquad Y_i=i\partial_k.
$$
$\Phi(0)$ 表实验室原点的磁场型。取[径向试腿](cluster.md#一族共同试腿)的 $I f=[\,e^{\alpha y} f(e^y)a_i\,]$，$y=\log\Lambda$，$0<\alpha\le\delta<1/4$。$z$ 为正紧 $b$ 带和紧 $Y$ 支撑的光滑外波。$f(\lambda)=F(\lambda^2)$，$F\in C_c^\infty(\mathbb R)$。则
$$
        \boxed{\qquad
        \langle v,\Phi(0)\,z I f\rangle=0
                 \quad\big(v\in\mathcal V_{\rm soft}
                               \cap\operatorname{Dom}\sqrt a\big).
              \qquad}                                                \tag{1}
$$
允许任意这样的外波，不要求物理时间能量有硬截断。沿零面平移点和测试，可同样在任意 $(0,v_0,y_0)$ 读出。这里只说单枚磁场型，不由此断言全部局域列在两槽间消失。

## 低质量入射与物理真空腿

先说明固定能带的估计。令 $b$ 在输入槽为 $b_0\le b\le B$，$b_0>0$，$|k|\le K$，$K\ge1$，$M\le t$。取这一带内的向量 $\psi$，另取 $\eta\in\ker b$ 有能量上界。令 $p_\pm$ 为[单磁谱界][scalar]两份磁滑动幂减去 $1/2$，$0<p_-\le p_+<1/4$。则
$$
 \begin{aligned}
     |\langle\eta,\Phi(0)\psi\rangle|
        &\le C_{b_0,B}\sqrt K\,q(t)\|\psi\|
                      \|\mathbf1_{a\le t^2/(2b_0)}\eta\|,\\
           q(t)&=\begin{cases} t^{p_-},&t\le1,\\
                               t^{p_+},&t>1 .
                  \end{cases}
 \end{aligned}                                                       \tag{2}
$$
在最后一个能带边缘允许把门槛乘固定略大于一的常数，以下用放宽版。

对实际切线列取目标切线。因前向谱，$b=0$ 时横动量为零。由 07 [空间直线定理][ground]，$\eta$ 在真空中心支撑上。该支撑内局域表示及平移分别为物理真空表示的重数放大、物理平移与一份正能量平移的张量积。$b=0$ 迫使物理因子处于真空，因为原网没有非真空零质量壳。于是 $\eta=\Omega\otimes v$，其中旁观因子仅有法向动量 $a_s\ge0$。由[点型传递][pass]，在能带内 $\Phi(0)$ 约化真空中心支撑，并在此处为原点磁场张量恒等的型。对 $\Omega$ 的单磁输出，质量记为 $m$，故整份输出有
$$
                       M^2=m^2+2 b a_s .
$$
因此只需 $a_s\le t^2/(2b_0)$ 的 $v$。对 $b,k$ 的测度为 $db\,dk/b$，源的磁质量平方为 $d\rho_X(m)$ 在 $m\le t$ 上的积分，至多 $C q(t)^2$。用 Cauchy 即给 (2)，没有用真空支撑以外的表示分类。

说明对磁权直积分的读法。先给 $\eta$ 取 $a\le A$，再把其 $b$ 支撑取为 $b\le\epsilon_i\to_\omega0$ 的代表。$\psi$ 的能带用固定略宽的上盖。对单条实际切线的这两槽，(2) 放宽后的不等式加 $o_{\epsilon\downarrow0}(1)\|\eta\|\|\psi\|$ 在 $\eta$ 的 $b\le\epsilon$ 时一致成立，误差可依赖各固定能带。否则取违反列及目标切线，在其能量紧超积应用上段证明，低 $a$ 谱窗用略宽的连续上盖，即得矛盾。具体可把 $\eta$ 分为 $a\le 4t^2/b_0$ 和余下两段各自测试，后段的算子范数趋零，前段用不带投影的界。故逐条应用再积分并用 Cauchy 即可。对角选趋零的 $\epsilon_i$ 只需先在 $b$ 的连续窗内作超积。最后 $\eta\in\ker b\cap\operatorname{Dom}\sqrt a$ 时按 $a$ 上截断和[点型界][point]得到同式。

## 真二次剖面给出的额外半幂

取 $\eta\in\mathcal V_{\rm soft}$ 且原列支在 $Q_i\le D$。在正能量的原外波表示中，$a_i\le u^2$ 需要 $|k|\le\sqrt{2b}\,u$，$Q_i\le D$ 需要 $|Y|\le\sqrt{D/b}$。由 Fourier 区间投影的 Hilbert–Schmidt 上盖，与[无额外零能][tight]的同一计算，
$$
         \|\mathbf1_{a\le u^2}\eta\|
                       \le C D^{1/4}\sqrt u\,\|\eta\|.
                                                                    \tag{3}
$$
要先在原列去掉真空，那里 $b>0$，再在 $a$ 上用连续截断传递。无需将超积中 $b=0$ 直接代入两个原区间。$\eta=\chi(Q)v$，$\chi$ 实光滑紧支、$v\in\mathcal V_{\rm soft}$ 时，符号 $\chi(Q)$ 代表原列的连续演算，$\operatorname{supp}\chi\subset[-D,D]$。此时 (3) 同样成立，且 $v$ 在 $\sqrt a$ 图时 $\eta$ 在该图，由 [08 的截断证明][tight]。

令 $f_R(\lambda)=\chi_0(\lambda/R)$，$\chi_0$ 是光滑紧窗，在 $[0,1]$ 为一。令 $\xi_R=z I f_R$，$R\ge1$。由[试腿能量 (1)](cluster.md#一族共同试腿)，内部两范数分别至多 $C R^\alpha$ 和 $C R^{\alpha-1}$。将 $|k|$ 分成中心片及二幂片，用 $z$ 的快速衰减吸收 (2) 的 $\sqrt K$。再按 $M\asymp t$ 分片，在 $M\le1/R$ 上作一整段，(2)–(3) 给
$$
 \begin{aligned}
     |\langle\chi(Q)v,\Phi(0)\xi_R\rangle|
       &\le C_{\chi,z}\|v\|
          \left(R^{\alpha-1/2-p_-}
           +\sum_{1/R<t\le1} t^{p_-+1/2}R^{\alpha-1}/t
           +\sum_{t>1} t^{p_+}R^{\alpha-1}/t\right)\\
       &\le C'_{\chi,z}\|v\| R^{\alpha-1/2-p_-}\longrightarrow0 .
 \end{aligned}                                                       \tag{4}
$$
这里用 $p_-+1/2<1$。各分带求和也可先在总能量截断中进行，再用两槽的半阶图撤去。

## 把截断移回输入

由 [08 磁点换槽 (5)][tight]，(4) 左边等于
$|\langle v,\Phi(0)\chi(Q)\xi_R\rangle|$。
$Q$ 的真谱乘法在 $z I f_R$ 的坐标内为 $b(Y^2+\lambda^2)$，所以 $R>\sqrt{D/b_0}$ 后此向量与 $R$ 无关。右侧趋零，得到对每一枚固定 $\chi$ 的严格消去。

最后在 $(b,Y)$ 的紧支撑内写
$$
              z(b,Y)F(\lambda^2)
                  =z(b,Y)F\big(Q/b-Y^2\big) .
$$
在该支撑上右边只需一个固定紧 $Q$ 段。将光滑函数补紧平台后在稍大的长方体内作 Fourier 级数，可按任意固定有限阶导数一致逼近为 $z_j(b,Y)\chi_j(Q)$ 的有限和，所有 $\chi_j$ 有共同紧支撑，$z_j$ 同样可取在一份固定的正紧 $b$ 带和有界 $Y$ 段内。此时先选共同充分大的 $R$，由 (1) 的径向图界和 $k=-i\partial_Y$，一次导数一致收敛便给出 $\sqrt a$ 图收敛。这里用的径向图界是[径向试腿 (1)](radial.md)，对外变参数也可先在有限 Fourier 和上逐项估计，再用系数快降。以[点型界][point]取极限，得 (1)。

[scalar]: ../light/scalar.md
[point]: ../shellflux/point.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[vacuum]: ../../20261211-ising-c4-07-radial-comparison/massless/singular.md#真空副本
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[pass]: ../../20261211-ising-c4-07-radial-comparison/massless/point.md#两端都落在窄窗
