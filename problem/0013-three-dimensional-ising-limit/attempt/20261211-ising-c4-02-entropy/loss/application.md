# 齐次能量可比蕴含磁点波等号

ising-c4-02，Lacia。依 [磁二点加权](../weight.md)、[磁标量谱比较](../scalar.md)、[整锥点波](../charge.md)。本页分析假定饱和及额外能量可比输入时的结论，**没有从实际 Ising 证明这些输入**。

## 条件结论

按 $b,k$ 分解非真空空间。在 [磁标量稿 (1)](../scalar.md#表示) 的内部空间 $\mathcal K$ 上，令
$$
                 H=M^2/2,\qquad Q=h=\Lambda^2 .
$$
假定这对算子满足 [辅助振子条件 (1)–(2)](oscillator.md#条件)，其中 $D$ 只管内部的径向伸缩，$H,Q$ 只管内部，不含横向部分。则支撑 $\operatorname{supp}\mu$ 的所有切线都以同一维数 $d$ 伸缩协变。无需另假定 $K_*<\infty$。

核心是磁参考嵌入 $J$ 全部落在 [最低谱带生成空间](ground.md) 中。令 $\delta=d-1/2$，对任意 $\delta<\kappa<1$ 都有
$$
                   J L^2(dM)\subset\mathcal H_< .                    \tag{1}
$$

## 磁点波

令 $P_>$ 为 $\mathcal H_>$ 上的投影。定义 $\mathcal E=\operatorname{Dom}\sqrt H$ 上的连续泛函
$$
           \Phi(v)=\int_0^\infty M^{d-1}(J^*v)(M)\,dM .
$$
这是由于 $J$ 交织质量谱演算且 $M^{d-1}(1+M^2)^{-1/2}$ 可积平方，恰需 $0<\delta<1$。用 $e^{-zM^2}$ 正则化被积式，$z>0$。由 [磁标量稿 (3)](../scalar.md#参考磁波)，所得配对是
$$
      \langle L f_z,v\rangle,\qquad
      f_z(R)=(2z)^{-\delta}R^{d-1}e^{-R^2/(4z)},\qquad
      \|f_z\|=C_d z^{-\delta/2}.
$$
对 $v\in\mathcal E\cap\mathcal H_>$，按 $R\in(0,\sqrt z]$ 和 $R\in(2^{j-1}\sqrt z,2^j\sqrt z]$，$j\ge1$，分段。每段由 [支撑 (5)](../scalar.md#支撑) 只与 $\Lambda\le2^j\sqrt z$ 的 $v$ 配对，首段记 $j=0$。各段的 $f_z$ 范数至多 $C z^{-\delta/2}e^{-c4^j}$。结合 [短长度式 (7)](ground.md#只需半阶域)，得
$$
  |\langle L f_z,v\rangle|
       \le C z^{(\kappa-\delta)/2}
                 \left(\sum_{j\ge0}2^{j\kappa}e^{-c4^j}\right)
                 (\|v\|+\sqrt{h_H(v)})\longrightarrow0,
$$
其中 $h_H(v)=\|\sqrt H v\|^2$。当 $2^j\sqrt z>1$ 只用范数上盖即可。故 $\Phi$ 在该空间上为零。因 $P_>$ 约化 $H$，对任意 $v\in\mathcal H_>$ 和任意 $z>0$，也有
$$
        0=\Phi(e^{-2zH}v)
         =\langle J[M^{d-1}e^{-z M^2}],v\rangle .
$$
由 Laplace 唯一性立即得 (1)。

## 物理截锥

回到 [点波稿](../charge.md) 的 $4ab=M^2+k^2$ 坐标。内部算子与横向算子记号分开写为
$$
 a=\frac{H+H_\perp}{2b},\quad H_\perp=k^2/2,\qquad
       Q_{\rm phys}=b(Q+Q_\perp),\quad Q_\perp=Y^2 .
$$
横向对 $H_\perp,Q_\perp$ 的法向抛物线由 $Y=i\partial_k$ 直接成立。内部由 [最低谱带结论](ground.md#结论) 及 [辅助振子 (7)](oscillator.md#法向抛物线) 对 $\mathcal H_<$ 成立。故在磁场波上，按 $b$ 分解，
$$
     e^{is a} Q_{\rm phys} e^{-is a}
       =Q_{\rm phys}+s(D+D_\perp)+s^2 a,\qquad
                 D_\perp=i[H_\perp,Q_\perp]/2 ,
$$
这里按型读。对 $\psi=JF(i e_0)$，由 [单向支撑](../scalar.md#支撑) 知 $Q_{\rm phys}$ 的期望至多参考值，$\langle a\rangle=p$ 有限。中间项由 $|\langle D\rangle|^2\le2\langle H\rangle\langle Q\rangle$ 在各纤维并作 Cauchy–Schwarz，故可积分。又 $J_W$ 固定 $\psi$，使 $a,Q_{\rm phys}$ 不变并反转 $i$，故 $q(s)$ 是偶函数。于是
$$
                q(s)=q(0)+p s^2,\qquad k(s)=-q(0)/s .
$$
由 [点波判据](../charge.md#判据) 即证支撑上的尺度律。进而由 [Mellin 稿 (4) 后](../mellin.md#复核后的精确式) 得到 $\Lambda L=LR$ 的双向谱演算交织。

若另用增广网的 $Q_{\rm phys}$，须核实同一楔模数据、同一磁波及上述单向支撑。若还知每个增广截锥代数包含原磁场截锥代数，且平均都对同一磁二点权，则增广截锥第一图块大于等于原磁场的第一图块，按 [预解积分](../charge.md#域与极限) 有 $k_{\rm mag}(s)\le k_{\rm aug}(s)$。因此增广网给零极限时原磁场同样为零。若增广网只对另一份不变概率建成，这个比较并未自动给出磁权的结论。

## 仍缺的输入

径向伸缩不是 [磁权换元](../scalar.md#表示) 的几何酉。前者生成元须由 (2) 的一阶项确定。若它存在并与几何酉强对易，两者之差产生的酉群仍可能沿角变量作用。条件 (1) 要求该作用不把低法向能量送到不可比的高法向能量。由角变量作用在底 Hilbert 空间中酉，不能直接推出其对齐次能量有界。
