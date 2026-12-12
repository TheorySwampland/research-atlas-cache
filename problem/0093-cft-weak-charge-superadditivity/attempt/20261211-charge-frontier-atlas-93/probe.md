# 常数阶的单个中性流检验

**目的。** 正截距所需的下界可由一个一、二点函数组合推出。精确 Ward 不等式作用于整个 SCFT。高斯模型中对应的有限项有严格负的解析上界。将后者上界传给前者仍是待证的关联函数匹配条件，不能用只是经典的相等替代。

## 精确不等式

用单位柱面及[实线性多重态](ward.md)，取 $\mathcal Q_\alpha,\overline{\mathcal Q}_\alpha$ 两种径向 Poincaré 超荷，径向伴随另用 $\dagger$。归一化如[投影证明](projection.md)。记 $J_A$ 为味流 $A$ 所在多重态的实底场，$\chi^A=[\mathcal Q,J_A]/\sqrt2$，$\widetilde\chi^A=[\overline{\mathcal Q},J_A]/\sqrt2$，在零时定义后作 Heisenberg 演化。对实光滑紧支撑、积分一的时间核 $h$，取

$$
\begin{aligned}
B^A_\alpha&=\frac1{\sqrt2}\int dt\,d\Omega\
 h(t)e^{it/2}\overline{\gamma_n^{\alpha\beta}}\,\chi^A_\beta(t,\Omega),\\
\widetilde B^A_\alpha&=\frac1{\sqrt2}\int dt\,d\Omega\
 h(t)e^{it/2}\overline{\gamma_n^{\alpha\beta}}\,\widetilde\chi^A_\beta(t,\Omega).
\end{aligned}
$$

$n$ 为径向单位向量，$\gamma_n$ 的 Frobenius 范数平方为二。在任意单位能量本征态中记 $M_A=\int d\Omega\,\langle J_A\rangle$。径向收缩的**和**由 $\{\overline{\mathcal Q},\mathcal Q\}=2\gamma\cdot P$ 得到，**差**由流多重态的归一化得到，即

$$
\begin{aligned}
\sum_\alpha\langle\{\overline{\mathcal Q}_\alpha,B^A_\alpha\}\rangle&=\langle A\rangle-M_A,\\
\sum_\alpha\langle\{\mathcal Q_\alpha,\widetilde B^A_\alpha\}\rangle&=-\langle A\rangle-M_A .
\end{aligned}
\tag{1}
$$

这里 $-M_A$ 来自径向变换 $-i\partial_t-1$ 作用于维数一的底场，时间导数在本征态中无贡献。相位补偿超荷随时间的演化。自由荷一复标量的 $J_A=\bar z z$ 给出 $j_\tau=-i(\bar z\dot z-z\dot{\bar z})$，固定两式的相对符号。

令 $\mu=\sqrt\delta$，取

$$
B^+_\alpha=\mu B^Q_\alpha-\delta B^F_\alpha,\qquad
B^-_\alpha=-\mu\widetilde B^Q_\alpha-\delta\widetilde B^F_\alpha .
$$

记 $\|C\|_{\mathrm a}^2=\langle\{C^\dagger,C\}\rangle$，并定义

$$
W_h=\frac12\sum_{\alpha,\pm}\|B^\pm_\alpha\|_{\mathrm a}^2-\delta M_F .
$$

对 $D=E,Q=q$，由 (1) 配平方有

$$
\begin{aligned}
E-\mu q+W_h
&=\frac18\sum_\alpha\left(
\|\overline{\mathcal Q}_\alpha^\dagger-2 B^+_\alpha\|_{\mathrm a}^2+
\|\mathcal Q_\alpha^\dagger-2 B^-_\alpha\|_{\mathrm a}^2
\right)\ \ge0.
\end{aligned}
\tag{2}
$$

计算用到了两组超荷的总迹 $8E$，交叉项中的 $\langle F\rangle$ 和 $M_Q$ 相消，不要求该态是超共形初级。$W_h$ 只用对 $Q,F$ 中性的流多重态。各项先涂抹，(2) 没有未定义的等时乘积。

如果另有一列 $q_i\to\infty$ 满足 $f(q_i)/q_i\to\mu$ 或下极限更低，则假设有合法单位 $k$，由 [SO(3) 序列判据](threshold.md) 得 $f(nk)\le\mu nk$。故**在这个子格上的每个基态，对每个核都有 $W_h\ge0$**。反例证明因而只需要在每个可能的这类序列上找出一次严格负值。即使不同序列使用不同核也可。

### 时间滤波

把 $B^\pm_\alpha$ 的无时间涂抹形式记为 $B^\pm_\alpha(0)$，只作为本征态间的矩阵元。若 $h\ge0$，则 $|\widehat h(\omega)|\le1$。例如 $B^\pm_\alpha\psi$ 在能量 $E'$ 处的振幅包含因子 $\widehat h(-(E'-E+1/2))$。共轭向量用相反移位。在一个有限维能量截断模型中，故有 $W_h\le W_{\rm equal}$，后者直接用等时反对易子。**完整 CFT 中的未涂抹正和可能发散。** 只有在同一有限截断上，或在确已对差值作匹配后，才能使用这种上界。即使是自由复场，流超伴中的双线性项也可从真空产生一个玻色子和一个费米子。无减法的高频正权不因低能轨道的平方饱和而消失。因此下面的解析有限项不能当作涂抹量的单调上界。

## 锥模型中的灵敏度

在[平衡支](cone.md)上，按式 (2) 的场归一化和二导数 sigma 模型的正则反对易子，$\chi^A$ 对应 $\partial m_A$。矩映射 $m_F=Ar^2$，两个 Killing 场的实模平方为 $r^2(A+(B-A)u^2)$ 与 $Br^2$。于是局域的等时经典组合恒为

$$
\frac12\{\mu^2 r^2[A+(B-A)u^2]+\delta^2 Br^2\}
-\delta Ar^2
=\frac{a-1}{8}r^2 u^2.
\tag{3}
$$

这里 $A=a/4$ 是度量系数。对任意半径和平衡角 $u=0$，常数及一阶变分均为零。由 $x=r_0\sqrt A\,u$ 得二次项为 $t\int x^2/2$，其中从此处起 $t=1-\delta$ 为参数。

在[固定荷高斯系统](fluctuation.md)内采用同一局域减法。每个横向哈密顿量对 $t$ 的偏导为 $-x^2/2$。由有限振子的 Hellmann–Feynman 恒等式，包括 $p_y=0$ 的约化零模，得到

$$
W_{\rm equal}^{\rm quad}
=\frac t2\sum_{\ell\ge0}
\left(\sum_{m=-\ell}^\ell\langle x_{\ell m}^2\rangle-1\right)
=-t C'(t).
\tag{4}
$$

这里使用实正交球谐。$1$ 是两个频率和的减法中 $t/2$ 的两倍导数。$\ell=0$ 的约化振子方差为 $1/(2\sqrt{1-t})$，不能将其按两个独立的非零模处理。式 (4) 是二次能量系统的有限项。它本身没有对原理论的正数无穷和作任意减法。

### 严格符号

沿用 $R_\ell,s_\ell,D_\ell,j,\lambda$ 的[记号](fluctuation.md)。对 $0\le t\le1/2$，

$$
R_0'(t)=\frac12-\frac1{4\sqrt{1-t}},\qquad
-R_\ell'(t)=\frac14\left[D_\ell'
+\frac{(2j-s_\ell)(2+D_\ell')}{s_\ell}\right]\quad(\ell\ge1),
$$

$$
D_\ell'=\frac{t}{\lambda\sqrt{1-t/\lambda}(1+\sqrt{1-t/\lambda})}.
$$

每个负尾的绝对值随 $t$ 增加，因 $D_\ell'$ 增而 $s_\ell$ 降。首个尾项用 $s_1(1/2)=\sqrt{9/2+2\sqrt3}>141/50$、$D_1'(1/2)<31/200$，得 $-R_1'<74/1000$。对 $\ell\ge2$，$\lambda\ge6$，有

$$
D_\ell'\le\frac{54t}{100\lambda},\quad
D_\ell\le\frac{27t^2}{100\lambda},\quad
s_\ell\ge\frac{195}{100}j,\quad
2j-s_\ell\le\frac{513t}{1000j},\quad
\frac{2+D_\ell'}{s_\ell}\le\frac{105}{100j}.
$$

这些分别由 $\sqrt{1-t/\lambda}>19/20$、$s_\ell^2=4j^2-2t-D_\ell$ 及差平方给出。故 $-R_\ell'\le 27t/(100\lambda)$，既保证一致可微，又给出

$$
C'(t)\ge\frac12-\frac{\sqrt2}{4}-\frac{74}{1000}
-\frac{27}{400}>\frac1{250}.
\tag{5}
$$

因此二次模型中 $W_{\rm equal}^{\rm quad}<-t/250$。由显式正尾导数和，$C$ 为凹函数，$C(0)=0$，故 $C(t)-tC'(t)\ge0$，与 (2) 的平方余项相容。

## 未证匹配

例如，若对每列 $q\to\infty$、$F=0$ 且 $E=f(q)\le\mu q$ 的基态，存在光滑归一化核族使 $\limsup W_h\le -tC'(t)+\varepsilon$，其中 $\varepsilon<t/250$，则该列不可能存在。仍需一列能量比上界才能用 (1) 的序列推论。这里把单个中性关联函数的检验目标从 $O(q)$ 缩到 $O(1)$。式 (3) 的平衡消去及 (5) 的余量不证明误差条件。需要处理重场、短距离接触项、时间滤波和任意竞争基态上低频涨落的匹配。

## 可精确优化的频率窗口

对任一给定的 $F=0,Q=q$ 基态 $\psi$，$B^\pm_\alpha$ 及其共轭不改变两味荷。取固定的实非负 $h_0$，再令 $h_T=h_0*g_T$，其中 $g_T(t)=g(t/T)/T$，$g$ 实、非负、紧支撑、光滑且积分一。频谱上这是再乘一个绝对值至多为一且在非零移位频率处趋零的因子。由 $B(h_0)\psi$ 及其伴随向量的平方可和性可用支配收敛。于是 $B(h_T)\psi\to0$，因为低于基态半单位的同荷态不存在；伴随向量则只剩 $E+1/2$ 的共振。任意积分一时间核都保留此共振。故

$$
\inf_h W_h
=\frac12\sum_{\alpha,\pm}
\|\Pi_{E+1/2}(B^\pm_\alpha(0))^\dagger\psi\|^2-\delta M_F.
$$

右边只取有限维矩阵元。更具体地，取 $R_{\rm sc}=r$ 的基态，$E>|r|$，令 $X=\mu q+\delta M_F$，$Y=\mu M_Q$。基态被降低能量的保形超荷消去。在两个自旋指标直和空间里，分别把上式的共振向量投影到 $(\overline{\mathcal Q}_\alpha\psi)_\alpha$ 与 $(\mathcal Q_\alpha\psi)_\alpha$ 的单条直线上。后两向量模平方为 $4(E-r)$ 和 $4(E+r)$，与对应共振向量的内积由 (1) 给出 $X-Y$ 和 $X+Y$。设正交余项模平方和的一半为 $W_\perp$。则

$$
\inf_h W_h=\mu q-E+
\frac{(X-2E)^2}{4E}+
\frac{(EY-rX)^2}{4E(E^2-r^2)}+W_\perp .
$$

这也检查了所需估计的方向。若仅用超荷后裔重写同一共振，而没有独立的上界，就会重新得到待比较的能量。
