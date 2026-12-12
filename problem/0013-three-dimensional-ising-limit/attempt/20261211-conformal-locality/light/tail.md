# 正长度接触在全轨道上的质量与自旋

沿用[异侧比值 (1)–(5)](ratio.md)的记号及候选上游，再取 [06 的质量分辨 (1)](../../20261211-c4-06-exterior-response/scalar/mass.md)。[06 的联合谱 (1)](../../20261211-c4-06-exterior-response/scalar/spin.md)与 [07 的单侧剖面 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/global/quadrant.md)已在不变概率下给出相关的高频极限。本页只处理接触向量 $N_1$，用 [02 的增量 (5)–(6)](../../20261211-ising-c4-02-entropy/balance/spin.md)在允许总质量无穷的情形直接取全极限。这样不必对整个剪切质量取平均。同期 02 在[联合核验](../../20261211-ising-c4-02-entropy/review/joint.md)用角窗与压缩得到同一纯角尾，记号 $L_v$ 和本页 $A$ 的方向相反。

## 必要条件

记
$$
   D=(1+M^2)^{1/2},\qquad A=\frac{2SM}{1+M^2},\qquad
   w_\rho(y)=\rho(\{y\}),\qquad
   t_\rho(y)=\sqrt{1/w_\rho(y)-1}.
$$
在 $w=0$ 时取 $t_\rho(y)=\infty$。定义 $[0,\infty]$ 上的概率 $H$ 为
$$
       \int f\,dH=\frac{\pi}{2B}\int d\sigma(\rho)
                               \int |y|f(t_\rho(y))\,d\rho(y).
                                                                    \tag{1}
$$
归一由[异侧比值 (3)](ratio.md)。若 C 失败，取上述 $m$，则
$$
 \boxed{\displaystyle
       R\langle DN_1,F(M,A/R)DN_1\rangle
      \ \longrightarrow\ \frac{B}{\pi}
                 \int H(du)\int_{\mathbb R} F(u,x)\,\frac{dx}{x^2}.
 }                                                                  \tag{2}
$$
$F$ 是 $[0,\infty]\times\mathbb R$ 上有界连续函数，且在 $x=0$ 的某一带内为零。以 $X_1$ 替代 $N_1$ 同样成立，因 (4) 中换轴只使 $A$ 变号。特别地
$$
   \lim_{R\to\infty}R\,\|\mathbf1_{|A|>R} DN_1\|^2=\frac{2B}{\pi}.
$$
$H(\{0\})=0$，因为 $w=1$ 不可能与方差一相容。$H(\{\infty\})$ 恰是按 $|y|$ 取权后的无原子质量占比。对普通范数即去掉 $D$ 时，右边添因子 $1/(1+u^2)$。所以在无原子情形，全部非零的角尾都由趋于无穷的质量段承受，普通范数看不到它。此处不预设内部位置是否有原子。

## 增量的质量读数

对实 $a$ 和 $R>2|a|+1$，令
$$
       d_R(a)=\sqrt R\,D(N_{1+a/R}-N_1),\qquad
       F_a(x)=(1-e^{iax})Z .
$$
后者在位置测度的等距膨胀中理解。由 (1) 前的正长度分解，
$\|F_a\|^2=2B|a|$。$U_{1/R}$ 将 $d_R(a)$ 送到
$$
       (1+M^2/R^2)^{1/2}(N_{R+a}-N_R)
           =(1+M^2/R^2)^{1/2} L_R F_a ,
$$
其中 $L_R$ 为 06 质量稿的相位调制压缩。$F_a$ 可先在正长度紧带上定义再取二次极限。这里的质量分辨可直接在整份直积分上使用，因内部二重对易式对有界光滑剖面有统一的图界，逐纤维相加成立。亦可逐纤维后对普通范数以 $\|F_a\|^2$ 支配。

对 $\psi\in C_c([0,\infty))$，将 $(1+u^2)\psi(u)$ 代入 06 质量稿 (1)，在原子上有 $(1+t_\rho(y)^2)w_\rho(y)=1$。得到
$$
 \lim_{R\to\infty}
      \langle d_R(a),\psi(M)d_R(b)\rangle
         =B(|a|+|b|-|a-b|)\int\psi\,dH .                            \tag{3}
$$
实际右边在积分前为
$$
   \int d\sigma(\rho)\int d\rho(y)\,\psi(t_\rho(y))
      \int_0^\infty
          (1-e^{-ia\lambda y})(1-e^{ib\lambda y})\,\frac{d\lambda}{\lambda^2}.
$$
取同时反射平均后为 (3)，$t_\rho$ 在同时反射下不变。对 $\psi=1$，用 02 的精确内积给 (3)，其中把 $MN_p/p$ 的前系数改为一，增量误差为 $O_a(R^{-1/2})$。再减掉无穷点的常数、一致逼近，得全部 $\psi\in C([0,\infty])$。本步利用了接触增量的完整复内积，不需分别控制无原子部分的质量图极限。

## 从相位读出尾测度

令 $\lambda_R$ 为 $R$ 倍的 $DN_1$ 在联合谱 $(M,A/R)$ 下的测度。由换轴式及 02 直积分增量 (5)，
$$
      d_R(a)=\sqrt R\big(e^{i(A/R)l_R(a,M)}-1\big)DN_1+o(1),
      \qquad l_R(a,u)=\int_0^a
           \frac{1+u^2}{(1+s/R)^2+u^2}\,ds .                       \tag{4}
$$
误差在 $a$ 的紧集一致，因 (5) 为零处的双侧小量。相位导数来自 $((p-iM)/(p+iM))^S$。在固定紧段 $l_R(a,u)=a+O_a(R^{-1})$，对 $u$ 一致。

由 (3)–(4) 对 $1\le a\le2$ 积分，得到
$$
                \sup_{R\ge R_0}\int\min(1,x^2)d\lambda_R(u,x)<\infty .
$$
确实，$l_R$ 的一阶导数一致趋一，故左侧权由 $|e^{ix l_R}-1|^2$ 对该段的平均从下控制。小 $|x|$ 用一阶展开，大 $|x|$ 换元后在长度有固定下界的区间积分，中间用紧性。增量一致有界也直接来自 02 内积。对同一向量改变 $R$，得
$$
   \lambda_R\{|x|>K\}\le C/K,\qquad
       \int_{|x|<\delta} x^2 d\lambda_R\le C\delta                   \tag{5}
$$
对固定 $K\ge1,\ 0<\delta<1$ 和充分大的 $R$ 成立。由此 (4) 中的 $l_R$ 可换成 $a$，只需先在 $|x|\le K$ 用 $\int x^2$ 上盖。

任一离零模糊聚点 $\lambda$ 对每个 $\psi$ 给
$$
    \int\psi(u)(e^{-iax}-1)(e^{ibx}-1)\,d\lambda
          = B(|a|+|b|-|a-b|)\int\psi\,dH .
$$
两端去截断由 (5)。对 $a,b$ 作分布混合微分，即得 $x^2\psi(u)d\lambda$ 关于 $x$ 的边缘的 Fourier 变换，因 $(a,b)\mapsto b-a$ 满射，拉回后仍唯一决定原分布。该边缘为温和测度，见 (5)。右侧由 $B\,dH\,dx/(\pi x^2)$ 的同一积分给出，故离零唯一性及整个 (2) 成立。指示函数阈值的边缘无原子，可直接逼近。

**缺口**　要由此排除 $B>0$，还需控制质量在正紧段或高端的自旋尾。$H$ 是由真实剖面确定的概率，不能擅自把它设成离散或连续。
