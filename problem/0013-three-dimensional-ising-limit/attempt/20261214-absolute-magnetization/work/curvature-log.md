# 几何平均磁化与窄窗的对数势

[统一小值界 (5)](curvature-small.md#加强到所有尺度的伸缩指数尾)允许把[题定模型](../../../problem.md)的单位换成
$$
 D_R(f)=\exp E\log|M_{1/R}(f)|,\qquad R\ge2 .
$$
$f$ 取所有有限正对角高斯混合。$D_R$ 正齐次，不要求它为范数，也不假定符号事件有连续密度。对固定表 $D_R(f)\asymp_f q(R)$，其中 $q(R)$ 是[高斯稿](curvature-gaussian.md)所用的一枚球高斯标准差。事实上 $\log(|M_{1/R}(f)|/q(R))$ 的负端有 $Ce^{-c u^{1/3}}$ 上盖，正端由 Wick 控制。常数对所有权重和为一、宽度参数在给定紧正区间的混合一致。

## 判据

对 $p(x)=(4\pi)^{-3/2}e^{-|x|^2/4}$，有
$$
 \boxed{\quad \mathrm C \quad\Longleftrightarrow\quad
       \forall f,\quad E\log\left|\frac{M_{1/R}(f)}{M_{1/R}(p)}\right|
                    \text{ 随 }R\to\infty\text{ 收敛}.\quad}        \tag{1}
$$
两份磁和可以在同一样本上直接取比值。只需宽窗 $f$ 为 $a_j\in[1,2]^3$ 的[正高斯混合](curvature-gaussian.md#只问一条轴上的瞬时斜率)以及另加一枚任意正倍数的同心窄窗 $p_\delta(x)=\delta^{-3}p(x/\delta)$，$\delta=2^{-\ell}$。窄窗单独也列入。

在这个测试族上另有
$$
 a^{-\Delta}M_a\text{ 有非零全格距极限并收敛所有混合矩}
 \quad\Longleftrightarrow\quad
 \forall f,\quad D_R(f)\sim c_f R^{-\Delta},\quad 0<c_f<\infty.  \tag{2}
$$
右边允许各表起初各有指数，双侧可比性迫使它们相同。此处不声明临界指数区间或共形性质。

## 恢复一份真实随机比

由对数的统一可积性，在 $D_R(p)$ 单位下，沿任意给出子列极限 $T$ 的格距列有 $D_R(f)/D_R(p)\to D_T(f)=\exp E\log|T(f)|$。所有读数无零原子。故 (1) 必要。(2) 在 (1) 之后按[换单位](absolute.md#格点输入与紧性)即得。反向现设任意两条切线 $T,S$ 的上述 $D_T,D_S$ 在给定族上一致。

令 $d_\delta=D_T(p_\delta)=D_S(p_\delta)$，取 $Z_{T,\delta}=T(p_\delta)/d_\delta$，$Z_{S,\delta}$ 同理。两者的对数绝对值有一致负尾上盖，且有各阶正矩的一致上盖。确实对每个 $\delta$ 先让 $R\to\infty$，在窄窗上用它自身的宽度 $\delta R$，再让 $\delta\downarrow0$。选一条共同的 $\delta$ 子列，得两个无零原子的极限 $Z_T,Z_S$。由[同心窗的小协方差 (3)](curvature-bit.md#真格的解耦误差)及 FKG，$Z_T$ 与任一固定宽窗 $T(f)$ 联合收敛时相互独立，$S$ 侧同样成立。这里及下文的 $f$ 可为 $p$ 本身。

对 $u>0$，按假设可比较正混合 $f+(u/d_\delta)p_\delta$。因为 $E\log|Z_{T,\delta}|=0$，得到
$$
 E\log\left|u+T(f)/Z_{T,\delta}\right|
 =
 E\log\left|u+S(f)/Z_{S,\delta}\right|.                           \tag{3}
$$
只在 $u$ 的测试积分下令 $\delta\downarrow0$。对 $\phi\in C_c^\infty(0,\infty)$，$x\mapsto\int\phi(u)\log|u+x|du$ 连续，增长至多 $C_\phi(1+\log^+|x|)$，由对数的局部可积性和远端增长即得。两个随机比的正对数均一致可积。于是 (3) 传给 $T(f)/Z_T$ 与 $S(f)/Z_S$ 的对数势，按分布在正轴相等。这两份极限比对称，且对数势局部可积，故在整条实轴上按分布相等，包括零点附近。

对任意概率 $\rho$，若 $\int\log(2+|x|)\rho(dx)<\infty$，其对数势 $u\mapsto\int\log|u-x|\rho(dx)$ 决定 $\rho$。在原点外的频率上，对数核的 Fourier 变换为 $-\pi/|\xi|$，约定指数 $e^{-iu\xi}$。为直接看到这点，可对 $\log\sqrt{u^2+s^2}$ 作 $s$ 导数，得到 $s/(u^2+s^2)$，Fourier 变换为 $\pi e^{-s|\xi|}$。在避开零频率的光滑紧支测试上从 $s=0$ 积分到无穷，远端常数没有贡献，得到上述公式。按 $\rho$ 积分时，空间测试的对数积分有 $C(1+\log^+|x|)$ 绝对上盖，频率测试避开原点，故势的变换为此乘子乘 $\widehat\rho$。特征函数在零处连续，唯一性即得。

因此 $T(f)/Z_T$ 与 $S(f)/Z_S$ 同律。对绝对值的对数取特征函数，独立性分离分母，除以 $f=p$ 的等式，在零附近取得[虚阶等式 (7)](curvature-bit.md#除去未知的窄窗)。同样的半平面延拓恢复任意正偶矩比，极化、逐轴高斯逼近及远距镜像恢复全场。这完成 (1)。

## 说明

(3) 没有要求异号时的对数势逐点收敛，也不需 $E|Z_T|^{-r}<\infty$。只在正实参数上测平均对数，就能恢复消掉未知窄窗后的全部矩比。量纲共同因子仍需由 (2) 中的一枚原始标尺选定。尚未证明 (1) 的真实格距极限。
